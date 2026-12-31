"""Branch the archived L3 trajectories, comparing continued drive to zero input."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from math import cos, pi, sin, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.rotating_wave_stability import (
    circular_history, rotation_translation_quotient_distance,
)
from experiments.current.reference.fifo_pair_readout_alias import (
    ARCHIVE, DIGESTS, END, HORIZON, load_verified,
)
from experiments.current.reference.fifo_two_write_overlap import BASE, CONFIG, EPS, Zero


THETA = 0.007906661462435524
RADIUS = 0.9448058117057436
LAG = round(pi / (2 * THETA))
SPEED = 2 * RADIUS * sin(THETA / 2)


def continue_path(past, config, count, rng):
    """Past is chronological, ending at the head. Return only the new writes."""
    horizon = core.memory_horizon(config)
    if past.ndim != 2 or past.shape[1] != config.dim or len(past) < horizon:
        raise ValueError("full history required")
    history = past[-horizon:][::-1].copy()
    weights = core.exponential_memory_weights(config.alpha, horizon, memory_mass=config.memory_mass)
    x = history[0].copy()
    future = np.empty((count, config.dim))
    for i in range(count):
        x = core.finite_memory_step(x, history, weights, config, rng=rng)
        history, _ = core.update_history(history, x, horizon)
        future[i] = x
    if not np.isfinite(future).all():
        raise ArithmeticError("nonfinite continuation")
    return future


def forecast(prefix, count, theta, lag):
    """Two predetermined samples, separated by approximately one quarter-turn."""
    if not 0 < lag < len(prefix) or abs(sin(lag*theta)) < 0.5:
        raise ValueError("invalid or poorly conditioned phase anchors")
    j = np.arange(1, count+1)
    return (np.sin((lag+j)*theta)*prefix[-1] - np.sin(j*theta)*prefix[-lag-1])/sin(lag*theta)


def rms(values):
    return float(np.sqrt(np.mean(np.square(values))))


def measure(last, future, sign):
    if future.shape != (2*HORIZON, 2) or sign not in (-1, 1):
        raise ValueError("two complete horizons and known rotation sign required")
    edges = np.diff(np.vstack((last, future)), axis=0)
    late = edges[HORIZON:]
    speed = np.linalg.norm(late, axis=1)
    v = edges[:, 0]
    predicted = forecast(v[:HORIZON], HORIZON, THETA, LAG)
    residual = v[2:] - 2*cos(THETA)*v[1:-1] + v[:-2]
    target = circular_history(radius=RADIUS, theta=THETA, horizon=HORIZON) * [1, sign]
    shape, _ = rotation_translation_quotient_distance(
        future[-HORIZON:][::-1], target, alpha=CONFIG.alpha, memory_mass=CONFIG.memory_mass,
    )
    z = late[:, 0] + 1j*late[:, 1]
    turn = float(np.mean(np.angle(z[1:]*z[:-1].conj())) / (sign*THETA))
    metrics = dict(
        speed_min=float(min(speed)/SPEED), speed_max=float(max(speed)/SPEED),
        x_rms=rms(late[:, 0])*sqrt(2)/SPEED, turn_ratio=turn, shape=shape/RADIUS,
        early_residual=rms(residual[:HORIZON-2])/EPS,
        late_residual=rms(residual[-HORIZON:])/EPS,
        forecast_error=rms(v[HORIZON:]-predicted)/EPS,
    )
    if not np.isfinite(list(metrics.values())).all():
        raise ArithmeticError("nonfinite diagnostics")
    return metrics


def classify(m):
    if m["speed_max"] <= 0.01:
        return "motion-lost"
    if m["shape"] > 0.10 or any(not 0.9 <= m[k] <= 1.1 for k in (
        "speed_min", "speed_max", "x_rms", "turn_ratio",
    )):
        return "off-orbit"
    errors = m["late_residual"], m["forecast_error"]
    if max(errors) <= 0.1:
        return "clock"
    if min(errors) >= sqrt(0.5):
        return "residual"
    return "inconclusive"


def resume_rng(past, seed):
    rng = np.random.default_rng(seed)
    rng.normal(size=(END-1, 2))
    last = continue_path(past[:-1], CONFIG, 1, rng)[0]
    if np.max(abs(last-past[-1])) > 1e-13:
        raise ArithmeticError("failed to reproduce the last archived write")
    return rng


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    info = load_verified(root / ARCHIVE)
    if (info["epsilon"], info["theta"], info["radius"], info["numpy"]) != (
        EPS, THETA, RADIUS, np.__version__,
    ) or core.memory_horizon(CONFIG) != HORIZON:
        raise ValueError("configuration mismatch")
    paths = np.load(root / ARCHIVE / "empty_positions.npy", allow_pickle=False)
    if paths.shape != (2, 4, END+1, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid archive")
    seeds = [s for group in info["seeds"] for s in group]
    signs = [r["accepted_sign"] for group in info["empty"] for r in group]
    report = dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                  archive_sha256=DIGESTS, cutoff=END, horizon=HORIZON, lag=LAG,
                  epsilon=EPS, radius=RADIUS, theta=THETA)
    blocks = []
    for arm, cfg in (("driven", CONFIG), ("silent", replace(CONFIG, epsilon=0.))):
        rows, futures = [], []
        for path, seed, sign in zip(paths.reshape(-1, END+1, 2), seeds, signs, strict=True):
            rng = resume_rng(path, seed) if arm == "driven" else Zero
            future = continue_path(path, cfg, 2*HORIZON, rng)
            metrics = measure(path[-1], future, sign)
            rows.append(dict(seed=seed, sign=sign, state=classify(metrics), **metrics))
            futures.append(future)
        report[arm] = rows
        blocks.append(futures)
        states = {row["state"] for row in rows}
        if arm == "driven" and states != {"residual"}:
            report["outcome"] = "control-unresolved"
            break
        if arm == "silent":
            report["outcome"] = next(iter(states)) if len(states) == 1 else "inconclusive"
    with destination.open("xb") as stream:
        np.save(stream, np.asarray(blocks), allow_pickle=False)
    with destination.open("rb") as stream:
        report["future_sha256"] = file_digest(stream, "sha256").hexdigest()
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    dest = parser.parse_args().output
    if dest.with_suffix(".npy").exists():
        raise FileExistsError("continuation archive already exists")
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3], dest.with_suffix(".npy")),
                  handle, indent=2, allow_nan=False)
        handle.write("\n")
