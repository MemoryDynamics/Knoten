"""Estimate the critical force coefficient from late drift and two signed works."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_projected_return import CFG
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, Zero


SOURCE = Path("reports/project/meta/preregistration/fifo_l3_critical_brake_2026-12-30.json")
DIGEST = "aa6fa4a358505c7123eddaabc0d455044ce21f2fbbc33d4203ffd5dba3d54d76"
IMPULSE = 0.02
DURATIONS = (8*HORIZON, 16*HORIZON)


def ports(weights, cfg):
    gain = cfg.eta*(11/18)*float(weights @ np.arange(len(weights)))
    if gain <= 1. or cfg.epsilon != 0.:
        raise ValueError("unforced-noise supercritical starting gain required")
    return ((replace(cfg, eta=cfg.eta/gain), 0.), (cfg, (gain-1)/cfg.alpha))


def ramp(n, horizon):
    """Prescribed velocities on the way from rest and on the way back."""
    m = horizon-1
    t = np.arange(1, n+1)/n
    factor = 6*n*((n+1)/2+m)/(n*n-1)
    loading = np.r_[t-factor*t*(1-t), np.ones(m)]/n
    return np.r_[loading, loading[::-1], np.zeros(m)]


def run(history, weights, port, count, *, impulse=0., demand=None):
    """Only the external force contributes to the measured work, not the brake."""
    cfg, gamma = port
    h = len(weights)
    if (history.shape != (h, 2) or cfg.epsilon != 0. or gamma < 0.
            or (demand is not None and (impulse != 0. or demand.shape != (count,)))):
        raise ValueError("invalid input")
    state = history.copy()
    raw = np.empty((count, 3))
    for i, row in enumerate(raw):
        x = state[0]
        free = core.finite_memory_step(x, state, weights, cfg, rng=Zero)
        drift = free-x
        force = impulse if i == 0 else 0.
        if demand is not None:
            force = (demand[i]-drift[0])/cfg.alpha + gamma*demand[i]
        drift[0] += cfg.alpha*force
        nxt = x+drift/(1+cfg.alpha*gamma)
        row[:] = nxt[0], nxt[1], force
        core.update_history(state, nxt, h)
    if not np.isfinite(raw).all():
        raise ArithmeticError("nonfinite path")
    return raw


def works(trace, n, h):
    split = n+h-1
    x, y, force = trace.T
    steps = np.diff(x, prepend=0.)
    if (abs(y).max() > 1e-14 or abs(steps-ramp(n, h)).max() > 1e-13
            or abs(x[split-h:split]+np.arange(h-1, -1, -1)/n).max() > 1e-11
            or abs(x[-h:]).max() > 1e-11):
        raise ArithmeticError("invalid prescribed cycle")
    loading = float(steps[:split] @ force[:split])
    release = float(steps[split:] @ force[split:])
    return dict(n=n, loading=loading, release=release,
                lower=-2*n*n*release, upper=2*n*n*loading, midpoint=n*n*(loading-release))


def reference(weights, port):
    age = np.arange(len(weights))
    delay = (weights @ (age*(age+1)))/(2*(weights @ age))
    cfg, gamma = port
    return float(delay*(1+cfg.alpha*gamma)/cfg.alpha)


def verdict(mass, impulse_mass, coarse, fine):
    if abs(impulse_mass/mass-1.) > 1e-4:
        return "impulse-miss"
    if not all(row["lower"] <= impulse_mass <= row["upper"] for row in (coarse, fine)):
        return "work-miss"
    error = abs(fine["midpoint"]/impulse_mass-1)
    first = abs(coarse["midpoint"]/impulse_mass-1)
    if (max(1-fine["lower"]/impulse_mass, fine["upper"]/impulse_mass-1) <= 0.09
            and error <= 0.001 and first > 1e-8 and 0.10 <= error/first <= 0.50):
        return "matched"
    return "inconclusive"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    info = json.loads((root/SOURCE).read_bytes())
    source = (root/SOURCE).with_suffix(".npy")
    h = HORIZON
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["raw_sha256"] != DIGEST
                or info["outcome"] != "critical-tail" or core.memory_horizon(CFG) != h
                or info["rows"][0]["seed"] != 403000):
            raise ValueError("unexpected archive")
    prefix = np.load(source, allow_pickle=False)[0, -h:][::-1]
    w = core.exponential_memory_weights(CFG.alpha, h, memory_mass=CFG.memory_mass)
    setups = ports(w, CFG)
    raw = np.empty((), dtype=[("free", "<f8", (2, h, 3)), ("impulse", "<f8", (2, 2*h, 3))]
                   + [(str(n), "<f8", (2, 2*n+3*(h-1), 3)) for n in DURATIONS])
    for i, port in enumerate(setups):
        raw["free"][i] = run(prefix, w, port, h)
    mismatch = float(abs(raw["free"][0]-raw["free"][1]).max())
    if mismatch > 1e-10:
        raise ArithmeticError("free paths differ")
    rest = np.zeros_like(prefix)
    for i, port in enumerate(setups):
        raw["impulse"][i] = run(rest, w, port, 2*h, impulse=IMPULSE)
    rows = []
    for i, port in enumerate(setups):
        x = raw["impulse"][i, :, 0]
        velocity = float((x[-1]-x[h-1])/h)
        if velocity <= 0.:
            raise ArithmeticError("no positive impulse velocity")
        estimates = []
        for n in DURATIONS:
            demand = ramp(n, h)
            block = raw[str(n)][i]
            block[:] = run(rest, w, port, len(demand), demand=demand)
            estimates.append(works(block, n, h))
        expected = reference(w, port)
        measured = IMPULSE/velocity
        rows.append(dict(eta=port[0].eta, gamma=port[1], expected=expected, impulse=measured,
                         ramps=estimates, verdict=verdict(expected, measured, *estimates)))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    results = {row["verdict"] for row in rows}
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, free_gap=mismatch, rows=rows,
                outcome=results.pop() if len(results) == 1 else "mixed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    dest = parser.parse_args().output
    if dest.with_suffix(".npy").exists():
        raise FileExistsError("raw responses already exist")
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3], dest.with_suffix(".npy")),
                  handle, indent=2, allow_nan=False)
        handle.write("\n")
