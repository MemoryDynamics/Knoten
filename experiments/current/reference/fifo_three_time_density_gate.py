"""Three fixed-time density readings of one cold 3D FIFO ensemble."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri

from emergenz_knoten import core
from experiments.current.reference import fifo_transverse_momentum as flux


DELTA = 1/128
K = 32
TAU = K*DELTA
P = 200
REPLICA_FLOOR = -0.018772


def wave_moment(t):
    return (13+5*t**2/4)/(6*np.sqrt(2*np.pi)*np.sqrt(1+t**2/4))


def grid():
    # Conditional bin means integrate |s| exactly since zero is a bin boundary.
    def phi(s):
        return np.exp(-s*s/2)/np.sqrt(2*np.pi)

    def cdf(s):
        return ndtr(s)-(s**3+5*s)*phi(s)/6

    cut = np.array([brentq(lambda x: cdf(x)-p, -12., 12.) for p in np.arange(1, 8)/8])
    primitive = -(cut**4+6*cut**2+13)*phi(cut)/6
    s = 8*np.diff(np.pad(primitive, 1))
    z = 16*ndtri((np.arange(5)+0.5)/5)
    return np.stack(np.meshgrid(s, z, z, indexing="ij"), axis=-1).reshape(P, 3)


def evolve(points, steps):
    p = len(points)
    raw = np.empty((steps+3, p, 3))
    raw[:3] = points
    base = flux.WEIGHTS*DELTA**2/(p-1)
    weights = np.tile(base, (p, 1))
    for n in range(steps):
        old = raw[n:n+3][::-1].transpose(1, 0, 2).reshape(-1, 3)
        for i in range(p):
            weights[i] = flux.SELF*flux.WEIGHTS
            raw[n+3, i] = core.finite_memory_step(
                raw[n+2, i], old, weights.ravel(), flux.CFG, rng=flux.Zero)
            weights[i] = base
    return raw


def curvature(d):
    return float((d[0]-2*d[1]+d[2])/TAU**2)


def readout(raw, y):
    times = np.array([0, K, 2*K])
    slots = abs(raw[times[:, None]+2-np.arange(3), :, 0])/2
    corrected = abs(y[times, :, 0])/2
    e = np.max(abs(slots-corrected[:, None]), axis=1).mean(axis=1)
    minimum = slots.min(axis=1).mean(axis=1)
    maximum = slots.max(axis=1).mean(axis=1)
    minimum[1] = maximum[1]
    geometric = slots.mean(axis=2) @ (flux.WEIGHTS/flux.W)
    return dict(corrected=corrected.mean(axis=1).tolist(), geometric=geometric.tolist(),
                favorable=minimum.tolist(), reference=wave_moment(times*DELTA).tolist(),
                error=e.tolist())


def measure(raw):
    if raw.shape != (2*K+3, P, 3) or not np.isfinite(raw).all():
        raise ValueError("invalid observations")
    if not np.all(raw[:3] == grid()) or abs(raw+raw[:, ::-1]).max() > 1e-9:
        raise ArithmeticError("incorrect preparation or broken inversion symmetry")
    steps = np.diff(raw, axis=0)/DELTA
    y = raw[2:]-flux.SHIFT*(raw[2:]-raw[1:-1])
    u = (steps[1:]+(flux.B-1)*steps[:-1])/flux.B
    if abs(np.diff(y, axis=0)-DELTA*u[1:]).max() > 1e-12:
        raise ArithmeticError("shift identity failed")
    d = readout(raw, y)
    if abs(d["corrected"][0]-wave_moment(0.)) > 1e-12:
        raise ArithmeticError("initial moment mismatch")
    rates = {name: curvature(values) for name, values in d.items() if name != "error"}
    v = float(np.linalg.norm(steps, axis=2).max())
    vmax = float(np.max(np.linalg.norm(steps[2:], axis=2).max(axis=1)
                        /(DELTA*np.arange(1, 2*K+1))))
    overlap = max(float(np.exp(-np.sum((z[:, None]-z)**2, axis=2)/18).mean())
                  for z in y[1:-1, :, 1:])
    a = flux.W/flux.B*P/(P-1)*7/12*np.exp(-0.5)*overlap
    rest = flux.allowance(v)*DELTA/flux.DELTA
    loss = float(np.dot(d["error"], [1, 2, 1])/TAU**2)
    return dict(moments=d, rates=rates, speed=v, speed_over_time=vmax, overlap=overlap,
                attraction=float(a), rest=rest, loss=loss, floor=float(-a-rest-loss))


def verdict(row):
    r = row["rates"]
    if (row["speed_over_time"] > 0.060+1e-8
            or r["corrected"] < -row["attraction"]-row["rest"]-1e-8
            or r["favorable"] < max(REPLICA_FLOOR, row["floor"])-1e-8
            or r["favorable"] > r["geometric"]+1e-8):
        return "balance-miss"
    if min(row["floor"], REPLICA_FLOOR) <= r["reference"]/2:
        return "unresolved"
    return "separated"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", flux.BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    raw = evolve(grid(), 2*K)
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    result = measure(raw)
    return dict(head=git("rev-parse", "HEAD"), base=flux.BASE, numpy=np.__version__,
                raw_sha256=digest, result=result, outcome=verdict(result))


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
