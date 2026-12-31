"""Frozen-history descent and a closed displacement-controlled work cycle."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.kernels import double_gaussian_potential
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, RADIUS, Zero


def potential(x, history, weights, cfg):
    return double_gaussian_potential(
        x, history, weights, sigma_rep=cfg.sigma_rep, sigma_att=cfg.sigma_att,
        amplitude_rep=cfg.amplitude_rep, amplitude_att=cfg.amplitude_att,
        deposition_kernel=cfg.deposition_kernel, deposition_sigma=cfg.deposition_sigma,
    )


def ledger(path, weights, cfg):
    """Use actual end points; motion with old slots and update at fixed head."""
    h = len(weights)
    if path.shape != (2*h, cfg.dim):
        raise ValueError("two full windows required")
    raw = np.empty((h, 3))
    before = potential(path[h-1], path[:h][::-1], weights, cfg)
    for i, x in enumerate(path[h:]):
        old = path[i:i+h][::-1]
        ahead = potential(x, old, weights, cfg)
        after = potential(x, path[i+1:i+h+1][::-1], weights, cfg)
        raw[i] = before, ahead, after
        before = after
    if not np.isfinite(raw).all():
        raise ArithmeticError("nonfinite ledger")
    return raw


def check_ledger(raw, path, weights, cfg):
    h = len(weights)
    before, ahead, after = raw.T
    drop = before-ahead
    write = after-ahead
    sq = np.sum((path[h:]-path[:h])**2, axis=1)
    expired = (cfg.amplitude_rep*np.exp(-sq/(2*cfg.sigma_rep**2))
               - cfg.amplitude_att*np.exp(-sq/(2*cfg.sigma_att**2)))
    q = 1-cfg.alpha
    predicted = (-cfg.alpha*ahead + weights[0]*(cfg.amplitude_rep-cfg.amplitude_att)
                 - q*weights[-1]*expired)
    discrepancy = float(max(abs(predicted-write)))
    gap = float(abs(write.sum()-drop.sum()-(after[-1]-before[0])))
    if discrepancy > 1e-12 or gap > 1e-11:
        raise ArithmeticError("potential ledger mismatch")
    floor = (1/cfg.eta-0.7)*np.sum(np.diff(path[h-1:], axis=0)**2, axis=1)
    return dict(drop=float(drop.sum()), write=float(write.sum()),
                change=float(after[-1]-before[0]), residual=discrepancy,
                margin=float(np.min(drop-floor)))


def cycle(weights, cfg, distance):
    """Scalar force along axis 0, added after the native free increment."""
    h = len(weights)
    if distance <= 0. or cfg.epsilon != 0.:
        raise ValueError("positive distance and silent step required")
    state = np.zeros((h, cfg.dim))
    ramp = np.linspace(0., distance, h+1)
    targets = np.concatenate((ramp[1:], np.full(h, distance), ramp[-2::-1], np.zeros(h)))
    raw = np.empty((4*h, 3))
    for i, target in enumerate(targets):
        x = state[0]
        free = core.finite_memory_step(x, state, weights, cfg, rng=Zero)
        force = (target-free[0])/cfg.alpha
        nxt = free.copy()
        nxt[0] += cfg.alpha*force
        if np.any(nxt[1:] != 0.) or abs(nxt[0]-target) > 1e-13:
            raise ArithmeticError("tracking error")
        raw[i] = nxt[0], force, force*(nxt[0]-x[0])
        core.update_history(state, nxt, h)
    if np.max(abs(state)) > 1e-13 or not np.isfinite(raw).all():
        raise ArithmeticError("cycle not closed")
    return raw


def summarize(ledgers, work, transport):
    if any(row["margin"] < -1e-12 or row["drop"] <= 1.
           or abs(row["change"]) >= 0.01*row["drop"] for row in ledgers):
        return "archive-conflict"
    if work < -0.75*transport:
        return "active-port"
    return "sign-conflict" if work >= 0. else "inconclusive"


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
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["future_sha256"] != DIGEST
                or info["outcome"] != "clock" or core.memory_horizon(CFG) != HORIZON):
            raise ValueError("unexpected archive")
    paths = np.load(source, allow_pickle=False)[1]
    if paths.shape != (8, 2*HORIZON, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    w = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    raw = np.empty((), dtype=[("potential", "<f8", (8, HORIZON, 3)),
                              ("cycle", "<f8", (2, 4*HORIZON, 3))])
    raw["cycle"][0] = cycle(w, replace(CFG, eta=0.), RADIUS)
    transport = float(raw["cycle"][0, :, 2].sum())
    if abs(transport-2*RADIUS**2/(HORIZON*CFG.alpha)) > 1e-12:
        raise ArithmeticError("uncoupled work mismatch")
    rows = []
    for path, block, origin in zip(paths, raw["potential"], info["silent"], strict=True):
        block[:] = ledger(path, w, CFG)
        rows.append(dict(seed=origin["seed"], **check_ledger(block, path, w, CFG)))
    raw["cycle"][1] = cycle(w, CFG, RADIUS)
    work = float(raw["cycle"][1, :, 2].sum())
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    mu = float(w @ np.arange(HORIZON))
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, rows=rows, first_moment=mu, gain=CFG.eta*(1-3.5/9)*mu,
                work=work, transport=transport, outcome=summarize(rows, work, transport))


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
