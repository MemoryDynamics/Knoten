"""Exact block ensembles at fixed total cross gain, with one tagged FIFO reader."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from math import comb
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.state import memory_centroid, place_finite_memory_state
from experiments.current.reference import fifo_critical_pair_balance as pair
from experiments.current.reference.fifo_l3_switch_off import BASE, Zero


PAIR = Path("reports/project/meta/preregistration/fifo_critical_pair_balance_2026-12-30.npy")
DIGEST = "2c29d0fd4969290ebc2001cf8d1352075a7119a91412c27a2dc7d0737c1ca42f"
STEPS = 256
SIZES = (1, 4, 16, 64)
UNIT = replace(pair.CFG, eta=1., max_memory=3, steps=STEPS)


def prepare(n):
    """Same placement as the archived pair, with a reflected second source."""
    (a, ca), (b, cb) = [pair.prepare(alpha, n) for alpha in pair.ALPHAS]
    middle = (memory_centroid(a)+memory_centroid(b))/2
    histories = np.stack([place_finite_memory_state(state, middle+[x, 0.]).memory
                          for state, x in [(a, -0.5), (b, -1.5), (b, 0.5)]])
    return histories, np.array([a.weights, b.weights, b.weights]), np.array([ca.eta, cb.eta, cb.eta])


def coefficients(counts, gains, n):
    """Remove only the particular reader, not its entire group."""
    counts = np.asarray(counts)
    if (counts.shape != gains.shape or np.any(counts < 0.) or counts.sum() <= 1
            or not np.isfinite(counts).all() or n <= 0):
        raise ValueError("invalid population")
    return np.diag(gains)+(counts[None, :]-np.eye(len(counts)))/((counts.sum()-1)*n*n)


def evolve(history, weights, gains, counts, n):
    factors = coefficients(counts, gains, n)
    live = np.flatnonzero(counts)
    state = history.copy()
    trace = np.zeros((n+1, len(counts), 2))
    trace[0, live] = state[live, 0]
    reads = (factors[:, :, None]*weights).reshape(len(counts), -1)
    for heads in trace[1:]:
        for i in live:
            heads[i] = core.finite_memory_step(
                state[i, 0], state.reshape(-1, 2), reads[i], UNIT, rng=Zero,
            )
        for i in live:
            core.update_history(state[i], heads[i], len(weights[i]))
    if not np.isfinite(trace).all():
        raise ArithmeticError("nonfinite path")
    return trace


def variation(state, tangent, weights, factors, change):
    """Directional derivative for all groups, including moving source marks."""
    d = state[:, None, :1]-state[None, :, :]
    h = tangent[:, None, :1]-tangent[None, :, :]
    r2 = (d*d).sum(axis=-1)
    rep = np.exp(-r2/2)
    att = (7/18)*np.exp(-r2/18)
    radial = rep-att
    along = (-rep+att/9)*(d*h).sum(axis=-1)
    derivative = (factors[:, :, None]*along+change[:, :, None]*radial)
    dv = derivative[..., None]*d+(factors[:, :, None]*radial)[..., None]*h
    return tangent[:, 0]+(weights[None, :, :, None]*dv).sum(axis=(1, 2))


def slope(history, weights, gains, balanced, size, n):
    """Velocity response to z=(right-left)/size, evaluated only at z=0."""
    factors = coefficients([1, size/2, size/2], gains, n)
    change = np.tile([0., -0.5, 0.5], (3, 1))/n**2
    state = history.copy()
    tangent = np.zeros_like(state)
    for heads in balanced[1:]:
        new = variation(state, tangent, weights, factors, change)
        state[:, 1:] = state[:, :-1].copy()
        state[:, 0] = heads
        tangent[:, 1:] = tangent[:, :-1].copy()
        tangent[:, 0] = new
    return float(n*(tangent[0, 0, 0]-tangent[0, 1, 0]))


def spread(speed, beta, blocks):
    size = len(speed)-1
    if not 1 <= blocks <= size or size % blocks:
        raise ValueError("equal positive block sizes required")
    probabilities = np.array([comb(blocks, k)/2**blocks for k in range(blocks+1)])
    values = speed[::size//blocks]
    z = np.linspace(-1., 1., blocks+1)
    rms = float(np.sqrt(probabilities @ values**2))
    error = float(np.sqrt(probabilities @ (values-beta*z)**2))
    return dict(blocks=blocks, rms=rms, linear_rms_error=error)


def measure(paths, size, n, setup):
    # Reflection about x=-1/2, with exchange of the two source labels.
    reader = paths[:, :, 0]
    gap = max(float(abs(reader[:, :, 0]+reader[::-1, :, 0]+1).max()),
              float(abs(reader[:, :, 1]-reader[::-1, :, 1]).max()))
    initial = reader[:, 1, 0]-reader[:, 0, 0]
    z = np.linspace(-1., 1., size+1)
    if gap > 1e-9 or initial[-1] >= -1e-8 or abs(initial/initial[-1]-z).max() > 1e-8:
        raise ArithmeticError("reflection or first-read control failed")
    speed = n*(reader[:, -1, 0]-reader[:, -2, 0])
    beta = slope(*setup, paths[size//2], size, n)
    blocks = (1, 4, 16, 64) if size == 64 else (1, size)
    return dict(size=size, gap=gap, first=float(initial[-1]), slope=beta,
                spreads=[spread(speed, beta, b) for b in blocks])


def verdict(rows):
    for row in rows:
        if row["slope"] >= -0.03 or min(s["rms"] for s in row["spreads"]) < 0.003:
            return "weak"
    last = rows[-1]["spreads"]
    if last[0]["rms"]/last[-1]["rms"] < 5:
        return "not-separated"
    for row in rows:
        for s in row["spreads"]:
            if s["blocks"] > 1 and s["linear_rms_error"] > 0.10*s["rms"]:
                return "nonlinear"
    return "block-scaling"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")

    archive = root/PAIR
    with archive.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != DIGEST:
            raise ValueError("unexpected archived pair")
    reference = np.load(archive, allow_pickle=False)[str(STEPS)][:, 2]
    setup = prepare(STEPS)
    raw = np.empty((), dtype=[(str(m), "<f8", (m+1, STEPS+1, 3, 2)) for m in SIZES])
    first = raw["1"]
    first[1] = evolve(*setup, [1, 0, 1], STEPS)
    mismatch = float(abs(first[1][:, [0, 2]]-reference).max())
    if not np.isfinite(mismatch) or mismatch > 1e-9:
        raise ArithmeticError("pair mismatch")
    first[0] = evolve(*setup, [1, 1, 0], STEPS)
    rows = []
    for size in SIZES[1:]:
        block = raw[str(size)]
        for k, trace in enumerate(block):
            trace[:] = evolve(*setup, [1, size-k, k], STEPS)
        rows.append(measure(block, size, STEPS, setup))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                raw_sha256=digest, source=DIGEST, pair_gap=mismatch, rows=rows,
                outcome=verdict(rows))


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
