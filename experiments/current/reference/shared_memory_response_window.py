"""Blind finite-window comparison on the existing linear vacuum reference."""

import argparse
from fractions import Fraction as Q
import json
from math import factorial
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.linalg import expm

from experiments.current.reference.shared_memory_receiver_calibration import A, C_SQ, G, OMEGA_SQ
from experiments.current.reference.shared_memory_window_prediction import (
    ERROR, UNIT, Unresolved, around, predict, spectrum,
)


def oracle(q, t, impulse=False, playback=False):
    """Direct rational matrix powers independently check each rounded observation."""
    a = A+C_SQ*q
    if not (a*OMEGA_SQ > G**2 and max(a, OMEGA_SQ)+abs(G) < 9):
        raise ValueError("fixed apparatus outside the assumed spectral band")
    u, m, uncoupled = Q(1), Q(0), Q(1)
    value = Q(0)
    for j in range(53):
        term = Q((-1)**j*t**(2*j), factorial(2*j))
        value += term*u
        if impulse:
            value += term*t*(uncoupled if playback else u)/(2*j+1)
        u, m, uncoupled = a*u-G*m, OMEGA_SQ*m-G*u, a*uncoupled
    tail = Q(21**106, factorial(106))*(1+Q(7, 107))
    return around(value, tail)


def readout(q, t, impulse=False, playback=False):
    # Positions: free visible, free memory, driven visible, driven memory.
    # The replay arm reads the free memory while retaining direct visible dynamics.
    a, b, g = float(A+C_SQ*q), float(OMEGA_SQ), float(G)
    stiffness = np.array([[a, -g, 0., 0.], [-g, b, 0., 0.],
                          [0., 0., a, -g], [0., 0., -g, b]])
    if playback:
        stiffness[2] = [0., -g, a, 0.]
    zero = np.zeros_like(stiffness)
    generator = np.block([[zero, np.eye(4)], [-stiffness, zero]])
    initial = np.array([1., 0., 1., 0., 0., 0., float(impulse), 0.])
    reading = round(float((expm(t*generator) @ initial)[2])*UNIT)
    check = oracle(q, t, impulse, playback)
    if not Q(reading, UNIT)-ERROR <= check.lo <= check.hi <= Q(reading, UNIT)+ERROR:
        raise ArithmeticError("rounding cell not independently certified")
    return reading


def distinguishable(live, replay):
    gap = live.lo-replay.hi
    return gap > max(Q(1, 100), live.hi-live.lo, replay.hi-replay.lo)


def audit():
    root = Path(__file__).resolve().parents[3]
    head = check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    report = {"head": head, "outcome": "inconclusive"}
    single = [round(float(np.cos(t))*UNIT) for t in range(8)]
    report["one_line_micro"] = single
    try:
        spectrum(single)
    except Unresolved as exc:
        report["one_line_rejection"] = str(exc)
    else:
        return {**report, "reason": "one line accepted"}

    passive = [[readout(q, t) for t in range(8)] for q in (0, 2)]
    report["visible_q0_q2_micro"] = passive
    try:
        bands = predict(*passive)
    except Unresolved as exc:
        return {**report, "reason": str(exc)}
    report["forecast_nano"] = {name: band.nano() for name, band in bands.items()}
    if not distinguishable(bands["live"], bands["replay"]):
        return {**report, "reason": "forecast intervals insufficiently separated"}

    # No readout at the withheld spatial frequency until both forecasts are final.
    base = readout(1, 2)
    observations = {"live": readout(1, 2, impulse=True),
                    "replay": readout(1, 2, impulse=True, playback=True)}
    report["held_out_q1_micro"] = {"base": base, **observations}
    measured = {name: around(Q(v-base, UNIT), 2*ERROR) for name, v in observations.items()}
    report["measured_nano"] = {name: band.nano() for name, band in measured.items()}
    contained = all(bands[k].lo <= v.lo <= v.hi <= bands[k].hi for k, v in measured.items())
    if contained:
        report["outcome"] = "separated-visible-forecast"
    else:
        report["reason"] = "held-out interval outside forecast"
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(audit(), handle, indent=2, allow_nan=False)
        handle.write("\n")
