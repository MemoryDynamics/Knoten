"""One fixed L3 comparison: prepared orbit versus empty native FIFO."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from subprocess import check_output, run

import numpy as np

from critical_native_gate import BASE, TIME_LIMIT_SECONDS
from emergenz_knoten import core
from emergenz_knoten.rotating_wave_stability import (
    circular_history,
    rotation_translation_quotient_distance,
)


RADIUS = 0.9448058117057436
THETA = 0.007906661462435524
ALPHA = 0.005
CHI = 1e-4
HORIZON = 2400
STEPS = 12_000
DWELL_START = 9_000
STRIDE = 10
PANELS = ((403000, 403001, 403002, 403003), (607000, 607001, 607002, 607003))
CONFIG = core.SimulationConfig(
    steps=STEPS, dim=2, epsilon=CHI * RADIUS * np.sqrt(ALPHA), eta=0.075,
    alpha=ALPHA, memory_mass=1.0, sigma_rep=1.0, sigma_att=3.0,
    amplitude_rep=1.0, amplitude_att=3.5, deposition_kernel="delta",
    memory_factor=12.0, max_memory=HORIZON, burn_in=1, sample_every=1,
)


def trajectory(config, seed, *, initial_history=None):
    history, filled = core.initialize_history(config)
    x = np.zeros(config.dim)
    if initial_history is not None:
        history[...] = initial_history
        x = history[0].copy()
        filled = len(history)
    weights = core.exponential_memory_weights(
        config.alpha, len(history), memory_mass=config.memory_mass
    )
    rng = np.random.default_rng(seed)
    path = np.empty((config.steps + 1, config.dim))
    path[0] = x
    for step in range(1, config.steps + 1):
        x = core.finite_memory_step(x, history[:filled], weights[:filled], config, rng=rng)
        history, filled = core.update_history(history, x, filled)
        path[step] = x
    return path


def measure(path, positive_target, *, start=DWELL_START, stride=STRIDE):
    if not np.isfinite(path).all():
        raise ValueError("nonfinite path")
    h = len(positive_target)
    negative_target = positive_target * [1, -1]
    max_d0 = []
    for target in (positive_target, negative_target):
        max_d0.append(max(
            rotation_translation_quotient_distance(
                path[n-h+1:n+1][::-1], target, alpha=ALPHA, memory_mass=1.0,
            )[0] / RADIUS
            for n in range(start, len(path), stride)
        ))
    edges = np.diff(path[start:], axis=0)
    complex_edges = edges[:, 0] + 1j * edges[:, 1]
    usable = bool(np.all(complex_edges != 0))
    signed_rate = float(np.mean(np.angle(complex_edges[1:] * complex_edges[:-1].conj())))
    signs = [sign for sign, distance in zip((1, -1), max_d0, strict=True)
             if distance <= 0.10 and usable and abs(signed_rate / THETA - sign) <= 0.10]
    return {"maximum_d0_over_r": max_d0, "signed_rate": signed_rate,
            "nonzero_edges": usable, "accepted_sign": signs[0] if signs else 0}


def classify(panels):
    hits = [sum(row["accepted_sign"] != 0 for row in panel) for panel in panels]
    if all(count >= 3 for count in hits):
        return "pass", hits
    if not any(hits):
        return "fail", hits
    return "inconclusive", hits


def run_worker(output):
    root = Path(__file__).resolve().parents[3]
    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("native core must come from the frozen source tree")
    if check_output(["git", "diff", "--name-only", BASE, "--", "src"], cwd=root).strip():
        raise ValueError("native source differs from the frozen baseline")
    if check_output(["git", "ls-files", "--others", "--exclude-standard", "--", "src"], cwd=root).strip():
        raise ValueError("untracked native source")
    if core.memory_horizon(CONFIG) != HORIZON:
        raise ValueError("the configured horizon does not match the candidate")
    output.mkdir(exist_ok=False)
    result = {"base": BASE, "head": check_output(["git", "rev-parse", "HEAD"], cwd=root,
              text=True).strip(), "numpy": np.__version__, "seeds": PANELS,
              "epsilon": float(CONFIG.epsilon), "steps": STEPS, "dwell_start": DWELL_START,
              "stride": STRIDE, "horizon": HORIZON, "radius": RADIUS, "theta": THETA}
    target = circular_history(radius=RADIUS, theta=THETA, horizon=HORIZON)
    for arm, initial_history in (("prepared", target - target[0]), ("empty", None)):
        paths = np.array([[trajectory(CONFIG, seed, initial_history=initial_history)
                           for seed in panel] for panel in PANELS])
        np.save(output / f"{arm}_positions.npy", paths, allow_pickle=False)
        result[arm] = [[measure(path, target) for path in panel] for panel in paths]
        if arm == "prepared" and not all(row["accepted_sign"] == 1
                                         for panel in result[arm] for row in panel):
            result["outcome"] = "technical-inconclusive-control"
            break
    else:
        result["outcome"], result["empty_hits"] = classify(result["empty"])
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
             str(args.native_approved_output.resolve())], env=env,
            timeout=TIME_LIMIT_SECONDS, check=True)


if __name__ == "__main__":
    main()
