"""A common memory cloud with different assignments of its oldest marks."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference import fifo_source_blocks as blocks
from experiments.current.reference.fifo_l3_switch_off import BASE


STEPS = 256
# Each letter refers to the left or right source pair, in that order.
CASES = ("CC", "FF", "FC", "CF")


def prepare(case, n):
    if case not in CASES:
        raise ValueError("unknown assignment")
    histories, w, eta = blocks.prepare(n)
    groups = [0, 1, 1, 2, 2]
    state = histories[groups]
    state[:, :, 0] += 0.5
    for start, label in zip((1, 3), case, strict=True):
        offset = np.array([-1., 1.])/(4*n)
        state[start:start+2, 1, 0] += offset
        state[start:start+2, 2, 0] += (2 if label == "C" else -2)*offset
    return state, w[groups], eta[groups]


def cloud(state):
    # All four B writers have the same age weights.
    return np.array([points[np.lexsort(points.T)] for points in state[1:].transpose(1, 0, 2)])


def leading():
    second = -2*np.exp(-0.5)-(7/18)*(1/81-1/3)*np.exp(-1/18)
    return float((1/25-1)*second/256)


def measure(paths, n):
    if paths.shape != (4, n+1, 5, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    reader = paths[:, :, 0]
    x = reader[:, :, 0]
    first = float(np.ptp(reader[:, 1], axis=0).max())
    null = float(abs(x[:2]).max())
    mirror = float(abs(reader[2]-reader[3]*[-1., 1.]).max())
    if max(first, abs(x[:, 1]).max()) > 1e-14 or max(null, mirror) > 1e-9:
        raise ArithmeticError("null or symmetry control failed")
    displacement = (x[2, 2]-x[3, 2])/2
    velocity = n*(x[2, -1]-x[2, -2]-x[3, -1]+x[3, -2])/2
    return dict(first=first, null=null, mirror=mirror, second=float(displacement),
                scaled=float(n**4*displacement), final_speed=float(velocity))


def verdict(row):
    if abs(row["scaled"]/leading()-1.) > 0.01:
        return "second-miss"
    if abs(row["final_speed"]) <= 1e-5:
        return "early-only"
    return "retained" if row["final_speed"] > 0. else "reversed"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    initial = [prepare(case, STEPS) for case in CASES]
    base = initial[0][0]
    for state, w, eta in initial:
        if not (np.array_equal(state[0], base[0]) and np.array_equal(state[:, :2], base[:, :2])
                and np.array_equal(cloud(state), cloud(base))
                and np.array_equal(w, initial[0][1]) and np.array_equal(eta, initial[0][2])):
            raise ArithmeticError("different initial observations")
    paths = np.stack([blocks.evolve(*setup, [1]*5, STEPS) for setup in initial])
    row = measure(paths, STEPS)
    with destination.open("xb") as stream:
        np.save(stream, paths, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, cases=CASES,
                raw_sha256=digest, coefficient=leading(), checks=row, outcome=verdict(row))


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
