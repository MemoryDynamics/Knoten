"""Bound the local drive of two archived L3 histories sharing age slots."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.rotating_wave import double_gaussian_gradient_factor


BASE = "9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef"
ARCHIVE = Path("paper/paper_i/evidence/native_empty_formation_gate_2026-12-14")
HASHES = {
    "empty_positions.npy": "9028e5dfd614787c6d33b828af842400822ed9fa7507fc2f76886eb5f4072041",
    "summary.json": "1a88982261893adf608c41400ec6f3f8f03569cef48bdaa238d5c3a7cb2c6294",
}
CHECKPOINTS = (9000, 10500, 11999)
SEEDS = ((403000, 403001, 403002, 403003), (607000, 607001, 607002, 607003))
HORIZON = 2400
FRACTION_LIMIT = 0.65
REPLAY_TOLERANCE = 1e-12
CONFIG = core.SimulationConfig(
    dim=2, eta=0.075, epsilon=0.0, alpha=0.005, memory_mass=1.0,
    sigma_rep=1.0, sigma_att=3.0, amplitude_rep=1.0, amplitude_att=3.5,
    deposition_kernel="delta", memory_factor=12.0, max_memory=HORIZON,
)


def allocation_bound(a, b):
    """Largest combined projection when each age goes to A, B, or neither."""
    a, b = np.asarray(a), np.asarray(b)
    if a.ndim != 1 or a.shape != b.shape or not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("slot projections must be aligned finite vectors")
    return float(np.sum(np.maximum(0, np.maximum(a, b))))


def slot_vectors(history, weights):
    displacements = history[0] - history
    factors = double_gaussian_gradient_factor(
        np.linalg.norm(displacements, axis=1),
        sigma_rep=CONFIG.sigma_rep, sigma_att=CONFIG.sigma_att,
        amplitude_rep=CONFIG.amplitude_rep, amplitude_att=CONFIG.amplitude_att,
    )
    return (-CONFIG.eta * weights * factors)[:, None] * displacements


def snapshot(path, step, weights, gaussian, epsilon, zero_noise_rng):
    history = path[step - len(weights) + 1:step + 1][::-1]
    incoming = history[0] - history[1]
    tangent = incoming / np.linalg.norm(incoming)
    slots = slot_vectors(history, weights)
    drift = np.sum(slots, axis=0)
    canonical = core.finite_memory_step(history[0], history, weights, CONFIG, rng=zero_noise_rng)
    from_archive = path[step + 1] - history[0] - epsilon * gaussian
    error = max(np.linalg.norm(drift - (canonical - history[0])),
                np.linalg.norm(drift - from_archive))
    if not np.isfinite(error) or error > REPLAY_TOLERANCE:
        raise ValueError("full archived drift does not match the native read")
    return slots @ tangent, float(error)


def audit(root):
    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("native core must come from the frozen source tree")
    if check_output(["git", "diff", "--name-only", BASE, "--", "src"], cwd=root).strip():
        raise ValueError("native source differs from the frozen baseline")
    if check_output(["git", "ls-files", "--others", "--exclude-standard", "--", "src"], cwd=root).strip():
        raise ValueError("untracked native source")
    for name, expected in HASHES.items():
        with (root / ARCHIVE / name).open("rb") as handle:
            if hashlib.file_digest(handle, "sha256").hexdigest() != expected:
                raise ValueError(f"archive content changed: {name}")
    summary = json.loads((root / ARCHIVE / "summary.json").read_text(encoding="utf-8"))
    paths = np.load(root / ARCHIVE / "empty_positions.npy", allow_pickle=False)
    if paths.shape != (2, 4, 12001, 2) or not np.isfinite(paths).all():
        raise ValueError("unexpected archived trajectory panel")
    if tuple(map(tuple, summary["seeds"])) != SEEDS or summary["horizon"] != HORIZON:
        raise ValueError("unexpected archived seeds or native horizon")
    weights = core.exponential_memory_weights(CONFIG.alpha, HORIZON, memory_mass=1.0)
    epsilon = summary["epsilon"]
    zero_noise_rng = np.random.default_rng(0)
    rows = []
    for pair, seeds in enumerate(zip(*SEEDS, strict=True)):
        innovations = [np.random.default_rng(seed).standard_normal((12000, 2)) for seed in seeds]
        for n in CHECKPOINTS:
            a, error_a = snapshot(paths[0, pair], n, weights, innovations[0][n], epsilon, zero_noise_rng)
            b, error_b = snapshot(paths[1, pair], n, weights, innovations[1][n], epsilon, zero_noise_rng)
            need_a, need_b = float(np.sum(a)), float(np.sum(b))
            if min(need_a, need_b) <= 0:
                raise ValueError("a full orbit has no positive tangential reference drive")
            need = need_a + need_b
            bound = allocation_bound(a, b)
            rows.append({"seeds": seeds, "step": n, "required_a": need_a, "required_b": need_b,
                         "combined_ceiling": bound, "combined_shortfall": need - bound,
                         "combined_fraction": bound / need, "max_native_error": max(error_a, error_b)})
    return {
        "head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "base": BASE, "numpy": np.__version__, "archive_hashes": HASHES,
        "rows": rows, "fraction_limit": FRACTION_LIMIT,
        "outcome": ("allocation-obstruction-pass"
                    if all(row["combined_fraction"] <= FRACTION_LIMIT for row in rows) else "inconclusive"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = audit(Path(__file__).resolve().parents[3])
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
