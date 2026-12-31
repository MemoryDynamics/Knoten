"""Same projected velocities, different initial fast memories: a trajectory contrast."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.integrate import solve_ivp

from emergenz_knoten import core
from experiments.current.reference import fifo_source_blocks as blocks
from experiments.current.reference.fifo_l3_switch_off import BASE


COUNTS = (128, 256, 512)
TIMES = np.arange(1, 5)/4
ORDER = [0, 2, 3, 1]  # Match B writers in II to I by projected velocity.
W = np.array([7/8, 37/64, 37/64, 37/64])
DELAY = np.array([5/4, 13/10, 13/10, 13/10])


def prepare(n):
    old, weights, eta = blocks.prepare(n)
    index = [0, 2, 2, 2]
    first = old[index]
    first[:, :, 0] += 0.5
    first[1:, 1, 0] += np.array([-3, 0, 3])/(8*n)
    second = first.copy()
    first[1:, 2, 0] += np.array([0, 7, -7])/(8*n)
    second[1:, 2, 0] += np.array([7, -7, 0])/(8*n)
    return first, second, weights[index], eta[index]


def coordinates(history, n):
    last = history[:, 0]-history[:, 1]
    prior = history[:, 1]-history[:, 2]
    y = history[:, 0]-(1-1/DELAY[:, None])*last
    u = n*(last+(DELAY[:, None]-1)*prior)/DELAY[:, None]
    return y, u


def check_preparation(first, second, n):
    if (not np.array_equal(first[:, :2], second[:, :2])
            or not np.array_equal(first[:, :, 1], second[:, :, 1])
            or not np.array_equal(first[0], second[0])
            or not np.array_equal(np.sort(first[1:, 2, 0]), np.sort(second[1:, 2, 0]))):
        raise ValueError("different initial clouds")
    y1, u1 = coordinates(first, n)
    y2, u2 = coordinates(second[ORDER], n)
    if (abs(u1-u2).max() > 1e-13 or abs(u1[:, 0]-np.array([0., 21., -21., 0.])/104).max() > 1e-13
            or abs(n*(y1[:, 0]-y2[:, 0])/2-np.array([0., -9., -9., 18.])/208).max() > 1e-12):
        raise ValueError("projected data mismatch")


def force_and_variation(x, y):
    d = x[:, None]-x[None, :]
    rep = np.exp(-d*d/2)
    att = (7/18)*np.exp(-d*d/18)
    power = d*(rep-att)
    slope = (1-d*d)*rep-(1-d*d/9)*att
    return power @ W/(3*DELAY), (slope*(y[:, None]-y[None, :])) @ W/(3*DELAY)


def reference():
    # The limiting y motion is a common translation, so only x is needed.
    def rhs(t, state):
        x, v, r, s = state.reshape(4, 4)
        a, b = force_and_variation(x, r)
        return np.concatenate((v, a, s, b))

    start = np.r_[[0., 1., 1., 1.], np.array([0., 21., -21., 0.])/104,
                  np.array([0., -9., -9., 18.])/208, np.zeros(4)]
    solution = solve_ivp(rhs, (0., 1.), start, method="DOP853", t_eval=TIMES,
                         rtol=1e-11, atol=1e-14)
    if not solution.success or not np.isfinite(solution.y).all():
        raise ArithmeticError("unresolved variational equation")
    return solution.y[8]


def early_coefficient():
    third = 2*np.exp(-0.5)-(7/18)*(-1/729+6/81-1/3)*np.exp(-1/18)
    return float(6.804*third/(72*8**3))


def observe(n):
    first, second, weights, eta = prepare(n)
    check_preparation(first, second, n)
    starts = [first, second]
    if n == COUNTS[-1]:
        starts.append(first[ORDER])
    return np.stack([blocks.evolve(start, weights, eta, [1]*4, n) for start in starts])


def measure(paths, n, prediction):
    x = paths[:, :, 0, 0]
    first = float(np.ptp(paths[:, 1, 0], axis=0).max())
    null = float(abs(paths[0][:, ORDER]-paths[2]).max()) if len(paths) == 3 else None
    if not np.isfinite(paths).all() or first > 1e-16 or (null is not None and null > 1e-9):
        raise ArithmeticError("first read or relabelling mismatch")
    half = (x[0]-x[1])/2
    measured = n*half[np.arange(1, 5)*n//4]
    return dict(n=n, first=first, null=null, second=float(n**5*half[2]),
                contrast=measured.tolist(), error=float(abs(measured-prediction).max()))


def verdict(rows, prediction):
    amplitude = float(abs(prediction).max())
    fine = rows[-1]
    if amplitude < 1e-6 or fine["n"]*fine["null"]/2 > 0.01*amplitude:
        return "unresolved"
    if any(abs(row["second"]/early_coefficient()-1) > 0.03 for row in rows):
        return "early-miss"
    if fine["error"] > 0.10*amplitude:
        return "late-miss"
    if fine["error"] > max(0.001*amplitude, 0.5*rows[0]["error"]):
        return "inconclusive"
    return "shift"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    prediction = reference()
    raw = np.empty((), dtype=[(str(n), "<f8", (3 if n == COUNTS[-1] else 2, n+1, 4, 2))
                              for n in COUNTS])
    rows = []
    for n in COUNTS:
        raw[str(n)] = observe(n)
        rows.append(measure(raw[str(n)], n, prediction))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                raw_sha256=digest, early=early_coefficient(), prediction=prediction.tolist(),
                rows=rows, outcome=verdict(rows, prediction))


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
