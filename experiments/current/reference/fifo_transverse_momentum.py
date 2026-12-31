"""One synchronous critical 3D write: a finite weighted momentum comparison."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri

from emergenz_knoten import core
from experiments.current.reference import fifo_source_blocks as blocks
from experiments.current.reference.fifo_l3_switch_off import BASE, Zero


CFG = replace(blocks.UNIT, dim=3, alpha=0.5)
H = 3
WEIGHTS = np.array([0.5, 0.25, 0.125])
SELF = 36/11
W = 7/8
B = 5/4
SHIFT = 1-1/B
DELTA = 1/256
SPEED = 1/8
WIDTH = 16
LONG = 37
TRANSVERSE = 5


def theta(s):
    u = np.clip(s, -0.25, 0.25)
    return 0.5+15/4*(u-32*u**3/3+256*u**5/5)


def weight(s):
    return 15/4*np.maximum(0., 1-16*s*s)**2


def grid(m, k, width):
    def cdf(x):
        return 0.5*(ndtr(x-2)+ndtr(x+2))

    s = np.array([brentq(lambda x: cdf(x)-p, -12., 12.) for p in (np.arange(m)+0.5)/m])
    z = width*ndtri((np.arange(k)+0.5)/k)
    points = np.stack(np.meshgrid(s, z, z, indexing="ij"), axis=-1).reshape(-1, 3)
    return s, z, np.repeat(points, 2, axis=0)


def prediction(s, z):
    # Separable double sums over one longitudinal and two transverse axes.
    p = 2*len(s)*len(z)**2
    ds = s[:, None]-s
    dz = z[:, None]-z

    def overlap(r):
        return float(np.mean(np.exp(-dz**2/(2*r*r)))**2)

    def transfer(r):
        return np.mean(theta(s)[:, None]*ds*np.exp(-ds**2/(2*r*r)))*overlap(r)

    gain = W*p/(B*(p-1))
    cold = gain*(transfer(1)-7/18*transfer(3))
    quantum = np.exp(-2)/np.sqrt(2*np.pi)*(4/np.cosh(0.5)**2-1)/4
    attraction = gain*(7/12)*np.exp(-0.5)*overlap(3)
    return dict(cold=float(cold), quantum_floor=float(quantum), attraction=float(attraction),
                overlap=overlap(3), kinetic=float(SPEED**2*weight(s).mean()))


def allowance(speed):
    c1 = (0.5+7/324)*(5/4)*speed**3/((11/18)*0.5*B)
    c2 = (1+7/18)*speed*(2*SHIFT*W+0.5)/B
    return DELTA*(c1+c2)


def histories(points, speed):
    if len(points) % 2 or not np.array_equal(points[::2], points[1::2]):
        raise ValueError("paired positions required")
    old = np.repeat(points[:, None, :], H, axis=1)
    offsets = (SHIFT-np.arange(H))*DELTA*speed
    old[::2, :, 0] += offsets
    old[1::2, :, 0] -= offsets
    return old


def observe(points, speed):
    old = histories(points, speed)
    # The self column replaces one cross column, including the oldest age.
    p = len(points)
    base = WEIGHTS*DELTA**2/(p-1)
    weights = np.tile(base, (p, 1))
    new = np.empty_like(points)
    for i, row in enumerate(new):
        weights[i] = SELF*WEIGHTS
        row[:] = core.finite_memory_step(old[i, 0], old.reshape(-1, 3), weights.ravel(), CFG, rng=Zero)
        weights[i] = base
    return np.concatenate((old, new[:, None]), axis=1)


def measure(trace, points, speed):
    if trace.shape != (len(points), 4, 3) or not np.isfinite(trace).all():
        raise ValueError("invalid observations")
    now, old, oldest, nxt = trace.transpose(1, 0, 2)
    last = now-old
    y0 = now-SHIFT*last
    y1 = nxt-SHIFT*(nxt-now)
    u0 = (last+(B-1)*(old-oldest))/(DELTA*B)
    u1 = (nxt-now+(B-1)*last)/(DELTA*B)
    if (abs(y0-points).max() > 1e-12 or abs(u0[::2]+u0[1::2]).max() > 1e-12
            or abs(u0[::2, 0]-speed).max() > 1e-12
            or abs(y1-y0-DELTA*u1).max() > 1e-12):
        raise ArithmeticError("initial match or position identity failed")
    h0, h1 = theta(y0[:, 0]), theta(y1[:, 0])
    rate = np.mean(h1*u1[:, 0]-h0*u0[:, 0])/DELTA
    transport = np.mean((h1-h0)*u1[:, 0])/DELTA
    force = np.mean(h0*(u1[:, 0]-u0[:, 0]))/DELTA
    if abs(rate-transport-force) > 1e-10:
        raise ArithmeticError("discrete balance mismatch")
    return dict(speed=speed, allowance=allowance(speed), rate=float(rate),
                transport=float(transport), force=float(force))


def verdict(rows, pred):
    cold, moving = rows
    if (abs(cold["force"]-pred["cold"]) > 1e-8 or any(
        row["transport"] < -1e-10 or abs(row["force"]-pred["cold"]) > row["allowance"]+1e-8
        or row["rate"] < -pred["attraction"]-row["allowance"]-1e-8 for row in rows
    )):
        return "balance-miss"
    if pred["attraction"]+moving["allowance"] > 0.5*pred["quantum_floor"]:
        return "unresolved"
    if pred["kinetic"] <= 1e-6 or abs(moving["transport"]/pred["kinetic"]-1.) > 0.05:
        return "transport-miss"
    if moving["rate"]-cold["rate"] < 0.5*pred["kinetic"]:
        return "masked"
    return "separated"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    s, z, points = grid(LONG, TRANSVERSE, WIDTH)
    pred = prediction(s, z)
    raw = np.stack([observe(points, speed) for speed in (0., SPEED)])
    rows = [measure(path, points, speed) for path, speed in zip(raw, (0., SPEED), strict=True)]
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                raw_sha256=digest, prediction=pred, rows=rows, outcome=verdict(rows, pred))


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
