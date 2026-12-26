"""Finite-time radial transfer between two disjoint balls, including high-k bounds."""

import argparse
from fractions import Fraction as Q
import json
from math import ceil, floor
from pathlib import Path
from subprocess import check_output

import mpmath
from mpmath import iv, libmp

from experiments.current.reference.shared_memory_receiver_calibration import A, C_SQ, G, OMEGA_SQ


NODES = 384
STEP = Q(1, 3)
PICO = 10**12
PIVOT = Q(17, 8)


def exact(value):
    return iv.mpf(value.numerator)/value.denominator


def finite_mode(lam, rate, duration):
    """Integral of exp(-rate*t)*sin(sqrt(lam)*t)/sqrt(lam) up to duration."""
    omega = iv.sqrt(lam)
    phase = omega*duration
    boundary = iv.cos(phase)+rate*iv.sin(phase)/omega
    return (1-iv.exp(-rate*duration)*boundary)/(rate*rate+lam)


def responses(visible, memory, coupling, pivot, rate, duration):
    gap = iv.sqrt((visible-memory)**2+4*coupling**2)
    fast = (visible+memory+gap)/2
    slow = (visible*memory-coupling**2)/fast
    weight = (memory-slow)/gap
    live = (weight*finite_mode(slow, rate, duration)
            + (1-weight)*finite_mode(fast, rate, duration))
    return {"live": live,
            "replay": finite_mode(visible, rate, duration),
            "pivot": finite_mode(pivot, rate, duration)}


def radial_weight(k, radius, distance):
    """Fourier weight for two translates of the same L2-normalized indicator."""
    z = k*radius
    shape = 3*(iv.sin(z)-z*iv.cos(z))/z**3
    return (2*radius**3/(3*iv.pi))*k**2*shape**2*iv.sin(k*distance)/(k*distance)


def tail_limit(nodes, step):
    cutoff = nodes*step
    if cutoff < 2 or 15*step >= 6:
        raise ValueError("outside the certified cutoff or support condition")
    return 4/cutoff**4


def enclose(total, tail):
    lo, hi = [Q(*libmp.to_rational(endpoint)) for endpoint in total._mpi_]
    if not 0 <= hi-lo <= Q(1, PICO):
        raise ArithmeticError("interval evaluation too broad")
    return {"partial": [floor(lo*PICO), ceil(hi*PICO)],
            "enclosed": [floor((lo-tail)*PICO), ceil((hi+tail)*PICO)]}


def classify(windows):
    if not all(row["enclosed"][0] <= 0 <= row["enclosed"][1]
               for row in windows["prefront"].values()):
        return "prefront-control-failed", "not-interpreted"
    first, second = windows["rate_1"], windows["rate_2"]
    if not (first["live"]["enclosed"][0] > 720_000_000
            and first["replay"]["enclosed"][1] < 640_000_000):
        return "local-forecast-not-confirmed", "not-interpreted"
    gap_1 = first["live"]["enclosed"][0]-first["pivot"]["enclosed"][1]
    gap_2 = second["pivot"]["enclosed"][0]-second["live"]["enclosed"][1]
    excluded = gap_1 > 10_000_000 and gap_2 > 1_000_000
    return "spatial-feedback-separated", "constant-term-excluded" if excluded else "unresolved"


def audit():
    if (A, C_SQ, G, OMEGA_SQ) != (Q(5, 2), 1, 1, 1):
        raise ValueError("reference no longer agrees with the fixed tail bound")
    root = Path(__file__).resolve().parents[3]
    head = check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    tail = tail_limit(NODES, STEP)
    settings = {"prefront": (1, exact(Q(3, 4))), "rate_1": (1, 12), "rate_2": (2, 12)}
    sums = {name: {arm: iv.mpf(0) for arm in ("live", "replay", "pivot")} for name in settings}
    h, radius = exact(STEP), exact(Q(1, 2))
    for j in range(1, NODES+1):
        k = j*h
        weight = h*radial_weight(k, radius, 2)
        for name, (rate, duration) in settings.items():
            arms = responses(k**2+exact(A), exact(OMEGA_SQ), exact(G),
                             k**2+exact(PIVOT), rate, duration)
            for arm, value in arms.items():
                sums[name][arm] += weight*value
    windows = {name: {arm: enclose(total, tail) for arm, total in arms.items()}
               for name, arms in sums.items()}
    outcome, secondary = classify(windows)
    return {"head": head, "nodes": NODES, "step": str(STEP), "tail": str(tail),
            "interval_backend": f"mpmath.iv {mpmath.__version__}", "dps": iv.dps,
            "scale": PICO, "windows": windows, "outcome": outcome, "secondary": secondary}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    iv.dps = 50
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(), handle, indent=2, allow_nan=False)
        handle.write("\n")
