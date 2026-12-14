"""Countercontrol for interpreting a surviving raw response after FIFO renewal."""

from __future__ import annotations

import argparse
from dataclasses import replace
import hashlib
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.rotating_wave import double_gaussian_gradient_factor
from emergenz_knoten.rotating_wave_stability import (
    circular_history,
    rotation_translation_quotient_distance,
)
from experiments.current.reference.fifo_l3_shared_age_budget import ARCHIVE, BASE, CONFIG, HASHES, HORIZON


START = 9000
CHECKPOINTS = (2400, 2600, 2800, 3000)
SEEDS = ((0, 0, 403000, -1), (1, 0, 607000, 1))
B_RADIUS = 2.2


def preparation(history):
    head = history[0]
    tangent = head - history[1]
    tangent = tangent / np.linalg.norm(tangent)
    normal = np.array([-tangent[1], tangent[0]])
    a_center = head + 4 * normal
    arms = np.stack((history.copy(), history.copy()))
    arms[0, -1] = a_center + tangent
    arms[1, -1] = a_center - tangent
    return arms, a_center


def first_contrast(arms, weights, config):
    x = arms[0, 0]
    r = np.linalg.norm(x - arms[:, -1], axis=1)
    factors = double_gaussian_gradient_factor(
        r, sigma_rep=config.sigma_rep, sigma_att=config.sigma_att,
        amplitude_rep=config.amplitude_rep, amplitude_att=config.amplitude_att,
    )
    return -config.eta * weights[-1] * (
        factors[0] * (x - arms[0, -1]) - factors[1] * (x - arms[1, -1])
    )


def replay(initial, weights, config, seed, *, start, steps):
    history = initial.copy()
    rng = np.random.default_rng(seed)
    rng.normal(size=(start, config.dim))
    path = np.empty((steps + 1, config.dim))
    path[0] = history[0]
    for k in range(1, steps + 1):
        path[k] = core.finite_memory_step(history[0], history, weights, config, rng=rng)
        history, _ = core.update_history(history, path[k], len(history))
    return path


def metrics(a, b, weights, alpha):
    normalized = weights / np.sum(weights)
    m = normalized.copy()
    m[0] = 1.0
    raw = float(np.sqrt(np.sum(m * np.sum((a - b)**2, axis=1))))
    quotient, angle = rotation_translation_quotient_distance(a, b, alpha=alpha, memory_mass=1.0)
    return {"raw": raw, "quotient": quotient, "angle": angle,
            "centroid_difference": float(np.linalg.norm(normalized @ (a - b)))}


def validate_source(root):
    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("native core must come from the frozen source tree")
    for cmd in (["diff", "--name-only", BASE, "--", "src"],
                ["ls-files", "--others", "--exclude-standard", "--", "src"]):
        if check_output(["git", *cmd], cwd=root).strip():
            raise ValueError("native source differs from the frozen baseline")
    for name, expected in HASHES.items():
        with (root / ARCHIVE / name).open("rb") as handle:
            if hashlib.file_digest(handle, "sha256").hexdigest() != expected:
                raise ValueError(f"archive content changed: {name}")


def audit(root):
    validate_source(root)
    archived = np.load(root / ARCHIVE / "empty_positions.npy", allow_pickle=False)
    summary = json.loads((root / ARCHIVE / "summary.json").read_text(encoding="utf-8"))
    config = replace(CONFIG, epsilon=summary["epsilon"])
    weights = core.exponential_memory_weights(config.alpha, HORIZON, memory_mass=config.memory_mass)
    archived_paths, rows = [], []
    for panel, i, seed, sign in SEEDS:
        if summary["seeds"][panel][i] != seed or summary["empty"][panel][i]["accepted_sign"] != sign:
            raise ValueError("the fixed archive cell does not match the recorded sign")
        original = archived[panel, i, START-HORIZON+1:START+1][::-1]
        arms, a_center = preparation(original)
        initial = original[0]
        if (np.max(np.linalg.norm(arms[:, :-1] - initial, axis=2)) >= B_RADIUS
                or np.min(np.linalg.norm(arms[:, -1] - initial, axis=1)) <= B_RADIUS):
            raise ValueError("the perturbation is not isolated to one A mark")
        paths = np.array([replay(arm, weights, config, seed, start=START, steps=CHECKPOINTS[-1])
                          for arm in arms])
        if not np.isfinite(paths).all():
            raise ValueError("nonfinite echo path")
        maximum_b = float(np.max(np.linalg.norm(paths - initial, axis=2)))
        minimum_a = float(np.min(np.linalg.norm(paths - a_center, axis=2)))
        if maximum_b >= B_RADIUS or minimum_a <= 1.1:
            raise ValueError("the prescribed identical visit calendars did not hold")
        expected = first_contrast(arms, weights, config)
        impulse = float(np.linalg.norm(expected))
        initial_error = float(np.linalg.norm(paths[0, 1] - paths[1, 1] - expected))
        if impulse <= 0 or initial_error > 1e-13:
            raise ValueError("the one-step contrast did not match the expired-mark pulse")
        reference = circular_history(radius=summary["radius"], theta=abs(summary["theta"]), horizon=HORIZON)
        reference *= [1, sign]
        data = []
        for n in CHECKPOINTS:
            a, b = paths[:, n-HORIZON+1:n+1][:, ::-1]
            target_d0 = max(rotation_translation_quotient_distance(
                h, reference, alpha=config.alpha, memory_mass=1.0,
            )[0] / summary["radius"] for h in (a, b))
            if target_d0 > .10:
                raise ValueError("a continuation lost the native L3 form")
            row = metrics(a, b, weights, config.alpha)
            row.update(step=n, target_d0=target_d0, raw_over_impulse=row["raw"] / impulse,
                       quotient_over_raw=row["quotient"] / row["raw"] if row["raw"] else None)
            data.append(row)
        archived_paths.append(paths)
        rows.append({"seed": seed, "orbit_sign": sign, "impulse": impulse, "impulse_error": initial_error,
                     "maximum_b_radius": maximum_b, "minimum_a_distance": minimum_a, "checkpoints": data})
    samples = [row for seed in rows for row in seed["checkpoints"]]
    if all(row["raw_over_impulse"] >= .10 and row["quotient_over_raw"] <= .10 for row in samples):
        outcome = "rigid-echo-counterexample-pass"
    elif all(row["raw_over_impulse"] <= .02 for row in samples):
        outcome = "no-resolved-echo-in-window"
    else:
        outcome = "inconclusive"
    return {"outcome": outcome, "base": BASE, "numpy": np.__version__, "archive_hashes": HASHES,
            "head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "start": START, "rows": rows}, np.array(archived_paths)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    output.mkdir(exist_ok=False)
    report, paths = audit(Path(__file__).resolve().parents[3])
    np.save(output / "positions.npy", paths, allow_pickle=False)
    pending = output / "summary.json.pending"
    with pending.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write("\n")
    pending.replace(output / "summary.json")


if __name__ == "__main__":
    main()
