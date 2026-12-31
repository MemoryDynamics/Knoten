"""Bound two-step harmonic ambiguity from stored L3 positions, without rerunning paths."""

import argparse
from fractions import Fraction as Q
from hashlib import file_digest
import json
from math import ceil, floor, isqrt
from pathlib import Path
from subprocess import check_output

import numpy as np


ARCHIVE = Path("paper/paper_i/evidence/native_empty_formation_gate_2026-12-14")
DIGESTS = {
    "summary.json": "1a88982261893adf608c41400ec6f3f8f03569cef48bdaa238d5c3a7cb2c6294",
    "prepared_positions.npy": "df642d473e87589fcf8986503e8738fabe976cd8c967c879da17af7b9a8365a3",
    "empty_positions.npy": "9028e5dfd614787c6d33b828af842400822ed9fa7507fc2f76886eb5f4072041",
}
R = Q(199, 200)
GRID = 10**12
OUTPUT = 10**18
START = 9000
END = 12000
HORIZON = 2400


def fresh_bounds(epsilon, harmonic):
    """Bounds for alpha*sqrt(1-exp(-(harmonic*epsilon)^2))."""
    t = harmonic*epsilon
    scale = (1-R)*t
    return scale/(1+t*t), scale


def increments(positions):
    """Round absolute differences of exact stored floats outwards on a fixed grid."""
    for first, last in positions.reshape(-1, 2, 2):
        x = abs(Q(float(last[0]))-Q(float(first[0])))*GRID
        y = abs(Q(float(last[1]))-Q(float(first[1])))*GRID
        yield floor(x), ceil(x), ceil(y)


def pair_bounds(positions, horizon):
    """Bound the final x diameter and every even read in any unit direction."""
    if (positions.ndim != 2 or positions.shape[1] != 2 or len(positions) % 2
            or horizon < 2 or horizon % 2 or len(positions) < horizon):
        raise ValueError("complete pairs and at least one full even FIFO required")
    largest_sq = lower = upper = 0
    keep, mass = R**2, 1-R
    for index, (xlo, xhi, yhi) in enumerate(increments(positions)):
        largest_sq = max(largest_sq, xhi*xhi+yhi*yhi)
        if 2*index >= len(positions)-horizon:
            # Old to new: sum alpha*r^(2j)*|dx|^3 in units of GRID^-3.
            lower = floor(keep*lower+mass*xlo**3)
            upper = ceil(keep*upper+mass*xhi**3)
    beta = Q(isqrt(largest_sq)+1, GRID)
    if beta >= 1:
        raise ValueError("small-angle envelope unavailable")
    p = 1+R
    low_factor = 2*R*mass*(1-beta**2/6)*(1-beta**2/12)/p**2
    high_factor = 2*R*mass/(p**2-R*beta**2)
    # 7/11 < 2/pi, the mean absolute projection of a planar unit vector.
    final_low = Q(7, 11)*low_factor*Q(lower, GRID**3)
    final_high = high_factor*Q(upper, GRID**3)
    all_high = high_factor*beta**3/p
    return beta, final_low, final_high, all_high


def summarize(path, seed):
    beta, lo, hi, cap = pair_bounds(path[START+1:END+1], HORIZON)
    if not 0 <= lo <= hi <= cap:
        raise ArithmeticError("inconsistent geometric bounds")
    return {"seed": seed, "beta_upper_pico": ceil(GRID*beta),
            "last_x_diameter": [floor(OUTPUT*lo), ceil(OUTPUT*hi)],
            "all_directions_upper": ceil(OUTPUT*cap)}


def load_verified(root):
    for filename, digest in DIGESTS.items():
        with (root/filename).open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != digest:
                raise ValueError(f"unrecognized archive {filename}")
    info = json.loads((root/"summary.json").read_text(encoding="utf-8"))
    if (info["outcome"] != "pass" or info["steps"] != END or info["dwell_start"] != START
            or info["horizon"] != HORIZON or info["empty_hits"] != [4, 4]
            or info["seeds"] != [list(range(403000, 403004)), list(range(607000, 607004))]):
        raise ValueError("formation metadata mismatch")
    return info


def audit(root):
    info = load_verified(root/ARCHIVE)
    epsilon = Q(info["epsilon"])
    lo, hi = fresh_bounds(epsilon, 2)
    floor_rms = floor(lo*OUTPUT)
    report = {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
              "scale": OUTPUT, "fresh_rms": [floor_rms, ceil(hi*OUTPUT)],
              "pair_start": START+1, "end": END, "horizon": HORIZON,
              "archive_sha256": DIGESTS, "outcome": "inconclusive"}
    for arm in ("prepared", "empty"):
        paths = np.load(root/ARCHIVE/f"{arm}_positions.npy", allow_pickle=False)
        if paths.shape != (2, 4, END+1, 2) or not np.isfinite(paths).all():
            raise ValueError("invalid native position data")
        rows = [summarize(path, seed) for panel, seeds in zip(paths, info["seeds"], strict=True)
                for path, seed in zip(panel, seeds, strict=True)]
        report[arm] = rows
        if any(row["all_directions_upper"] >= floor_rms for row in rows):
            report["unresolved_arm"] = arm
            return report
    report["outcome"] = "two-step-alias-below-fresh-scale"
    report["finite_tolerance_example_applies"] = (
        0 < epsilon < Q(7, 10**6)
        and max(row["beta_upper_pico"] for row in report["prepared"]+report["empty"]) <= GRID//100
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
