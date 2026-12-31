"""Critical pair: compare three fixed momentum conventions at two resolutions."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core, reciprocal_nodes
from emergenz_knoten.state import FiniteMemoryState
from experiments.current.reference.fifo_l3_projected_return import CFG
from experiments.current.reference.fifo_l3_switch_off import BASE


COUNTS = (256, 1024)
ALPHAS = np.array([0.5, 0.25])
SOURCE = np.array([7/8, 37/64])
DELAY = np.array([5/4, 13/10])
BALANCED = SOURCE*DELAY
START = np.array([0., 1/8])


def prepare(alpha, n):
    cfg = replace(CFG, steps=n, alpha=float(alpha), max_memory=3)
    h = core.memory_horizon(cfg)
    if h != 3 or cfg.dim != 2 or cfg.epsilon != 0.:
        raise ValueError("unexpected setup")
    weights = core.exponential_memory_weights(cfg.alpha, h, memory_mass=cfg.memory_mass)
    ages = np.arange(h)
    eta = 1/((11/18)*(weights @ ages))
    history = -ages[:, None]*START/n
    return FiniteMemoryState(history[0], history, weights), replace(cfg, eta=float(eta))


def observe(n):
    (a, first), (b, second) = [prepare(alpha, n) for alpha in ALPHAS]
    pair = reciprocal_nodes.reciprocal_pair_response(
        a, b, first, second_config=second, initial_center_separation=(1., 0.),
        first_noise=np.zeros((n, 2)), second_noise=np.zeros((n, 2)),
        sample_steps=range(n+1), cross_eta=1/n**2,
    )
    if pair.conditions != ("channel_off", "one_way", "reciprocal"):
        raise ValueError("unexpected arm order")
    return pair.positions


def motion(path):
    n = len(path)-1
    v = np.empty_like(path)
    v[0] = START
    v[1:] = n*np.diff(path, axis=0)
    return v


def momentum_error(v, masses):
    # The common initial transverse velocity is not subtracted from the energy.
    scale = float(np.max(abs(v[:, :, 0]) @ masses))
    if scale == 0.:
        raise ValueError("unresolved transfer")
    delta = (v-v[0])*masses[None, :, None]
    return float(np.linalg.norm(delta.sum(axis=1), axis=1).max()/scale)


def energy_error(path, v):
    r2 = np.sum((path[:, 0]-path[:, 1])**2, axis=1)
    potential = SOURCE.prod()*(np.exp(-r2/2)-3.5*np.exp(-r2/18))
    kinetic = (v*v).sum(axis=2) @ BALANCED/2
    delta = potential-potential[0]
    scale = float(abs(delta).max())
    if scale == 0.:
        raise ValueError("no potential variation")
    return float(abs((kinetic-kinetic[0])+delta).max()/scale)


def measure(paths, n):
    if paths.shape != (n+1, 3, 2, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid observations")
    off, one, both = paths.transpose(1, 0, 2, 3)
    null = max(float(abs(off[:, :, 0]-off[0, :, 0]).max()),
               float(abs(off[:, 0]-one[:, 0]).max()), float(abs(paths[0]-off[0]).max()))
    if null > 1e-10:
        raise ArithmeticError("control mismatch")
    v = motion(both)
    one_v = motion(one)
    transfer = [float(-v[-1, 0, 0]), float(v[-1, 1, 0]), float(one_v[-1, 1, 0])]
    row = dict(n=n, null=null, transfer=transfer)
    if min(transfer) < 0.03:
        return row
    return dict(**row, balanced=momentum_error(v, BALANCED),
                probe=momentum_error(v, DELAY/ALPHAS), source=momentum_error(v, SOURCE),
                one_way=momentum_error(one_v, BALANCED), energy=energy_error(both, v),
                inferred_ratio=transfer[1]/transfer[0])


def verdict(coarse, fine):
    if any("balanced" not in row for row in (coarse, fine)):
        return "weak-transfer"
    if fine["balanced"] > 0.005 or fine["energy"] > 0.02:
        return "balance-miss"
    if (fine["probe"] < 0.35 or fine["source"] < 0.012 or fine["one_way"] < 0.95):
        return "not-separated"
    if any(fine[k] > 0.5*coarse[k] or coarse[k] <= 1e-10 for k in ("balanced", "energy")):
        return "inconclusive"
    return "separated"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    for module in (core, reciprocal_nodes):
        if not Path(module.__file__).resolve().is_relative_to(root/"src"):
            raise ValueError("expected local modules")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    raw = np.empty((), dtype=[(str(n), "<f8", (n+1, 3, 2, 2)) for n in COUNTS])
    rows = []
    for n in COUNTS:
        raw[str(n)] = observe(n)
        rows.append(measure(raw[str(n)], n))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                raw_sha256=digest, rows=rows, outcome=verdict(*rows))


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
