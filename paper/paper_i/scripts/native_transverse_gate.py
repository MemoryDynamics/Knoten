"""Fixed H=2/H=3 comparison with one transverse observation per native walk."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from statistics import NormalDist
from subprocess import check_output, run

import numpy as np

from critical_native_gate import BASE, TIME_LIMIT_SECONDS


EPSILON = 1 / 64
STEPS = (30, 31, 32, 33)
PANEL_STARTS = (130_000, 160_000)
COUNT = 8192
Z_CRITICAL = NormalDist().inv_cdf(1 - 0.05 / (2 * 4))


def cross(a, b):
    return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]


def intervals(positions):
    v_prev, v, v_next = np.moveaxis(np.diff(positions, axis=-2), -2, 0)
    denominator = EPSILON * np.linalg.norm(v, axis=-1)
    if not np.isfinite(positions).all() or np.any(denominator == 0):
        raise ValueError("nonfinite positions or zero conditioning velocity")
    lag = v + v_prev
    b = 0.5 * np.exp(-0.5 * np.sum(lag * lag, axis=-1))
    predictor = b * cross(v_prev, v) / denominator
    response = cross(v, v_next) / denominator
    information = np.sum(predictor**2, axis=1)
    if not np.isfinite(information).all() or np.any(information == 0):
        raise ValueError("predictor has no finite information")
    estimates = np.sum(predictor * response, axis=1) / information
    width = Z_CRITICAL / np.sqrt(information)
    return {
        "estimate": estimates.tolist(),
        "information": information.tolist(),
        "intervals": np.column_stack((estimates - width, estimates + width)).tolist(),
    }


def classify(bounds, low, high):
    bounds = np.asarray(bounds)
    if np.all((bounds[:, 0] >= low) & (bounds[:, 1] <= high)):
        return "pass"
    if np.all(bounds[:, 1] < low) or np.all(bounds[:, 0] > high):
        return "fail"
    return "inconclusive"


def native_positions(core, horizon):
    config = core.SimulationConfig(
        steps=STEPS[-1], dim=2, epsilon=EPSILON, eta=4.0, alpha=0.5,
        memory_mass=1.0, sigma_rep=1.0, sigma_att=1.0, amplitude_rep=1.0,
        amplitude_att=0.0, deposition_kernel="delta", memory_factor=2.0,
        max_memory=horizon, burn_in=STEPS[0], sample_every=1,
    )
    expected_weights = [0.5, 0.25, 0.125][:horizon]
    positions = np.empty((len(PANEL_STARTS), COUNT, len(STEPS), 2))
    for panel, start in enumerate(PANEL_STARTS):
        for i in range(COUNT):
            result = core.simulate_finite_memory(config, seed=start + i)
            if not np.array_equal(result["sample_steps"], STEPS):
                raise ValueError("native sample schedule failed")
            if not np.array_equal(result["weights"], expected_weights):
                raise ValueError("native cutoff or weight normalization changed")
            positions[panel, i] = result["samples"]
    return positions


def run_worker(output):
    from emergenz_knoten import core

    root = Path(__file__).resolve().parents[3]
    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("native simulator was imported from outside the frozen src tree")
    changed = check_output(["git", "diff", "--name-only", BASE, "--", "src"], cwd=root)
    untracked = check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "--", "src"], cwd=root
    )
    if changed.strip() or untracked.strip():
        raise ValueError("the native src tree does not match the preregistered baseline")
    output.mkdir(parents=False, exist_ok=False)
    result = {
        "base": BASE,
        "head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "numpy": np.__version__, "epsilon": EPSILON, "steps": STEPS,
        "panel_starts": PANEL_STARTS, "count": COUNT,
    }
    control = native_positions(core, 2)
    np.save(output / "h2_positions.npy", control, allow_pickle=False)
    result["h2"] = intervals(control)
    if classify(result["h2"]["intervals"], -0.20, 0.20) != "pass":
        result["outcome"] = "technical-inconclusive-h2-control"
    else:
        target = native_positions(core, 3)
        np.save(output / "h3_positions.npy", target, allow_pickle=False)
        result["h3"] = intervals(target)
        result["outcome"] = classify(result["h3"]["intervals"], -1.35, -0.65)
    pending = output / "summary.json.pending"
    with pending.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, allow_nan=False, indent=2)
        handle.write("\n")
    pending.replace(output / "summary.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--native-approved-output", type=Path)
    mode.add_argument("--native-worker", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.native_worker is not None:
        run_worker(args.native_worker)
    else:
        env = os.environ.copy()
        for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                    "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS", "NUMBA_NUM_THREADS"):
            env[key] = "1"
        run([sys.executable, str(Path(__file__).resolve()), "--native-worker",
             str(args.native_approved_output.resolve())],
            env=env, timeout=TIME_LIMIT_SECONDS, check=True)


if __name__ == "__main__":
    main()
