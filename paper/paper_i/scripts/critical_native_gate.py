"""One fixed native Paper I comparison; the reference-only route runs no walks."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from subprocess import check_output, run
import sys


BASE = "9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef"
H = 1 / 64
STEPS = (64, 256)
PANEL_STARTS = (10_000, 90_000)
COUNT = 2048
ALPHA_TAIL = 0.05 / (2 * 8)
REFERENCE_GRIDS = ((4, 16, 512), (4, 32, 1024), (5, 32, 1024), (5, 64, 2048))
RADIAL_GRIDS = ((16, 32, 512), (16, 64, 1024), (25, 64, 1024), (25, 128, 2048))
TIME_LIMIT_SECONDS = 300


def crank_nicolson(up, down, killing, dt):
    import numpy as np
    from scipy.linalg import solve_banded

    lhs = np.array([
        np.r_[0.0, -dt * up[:-1] / 2],
        1 + dt * (up + down + killing) / 2,
        np.r_[-dt * down[1:] / 2, 0.0],
    ])

    def step(state, forcing):
        rhs = (2 - lhs[1]) * state + dt * forcing
        rhs[:-1] += dt * up[:-1] * state[1:] / 2
        rhs[1:] += dt * down[1:] * state[:-1] / 2
        return solve_banded((1, 1), lhs, rhs, check_finite=False)

    return step


def reference_row(radius: int, spatial_rate: int, time_rate: int) -> list[float]:
    import numpy as np

    a = 1 / spatial_rate
    dt = 1 / time_rate
    x = np.arange(-radius * spatial_rate, radius * spatial_rate + 1) * a
    potential = x**4 / 4
    up = np.r_[np.exp(-np.diff(potential) / 2) / (2 * a**2), 0.0]
    down = np.r_[0.0, np.exp(np.diff(potential) / 2) / (2 * a**2)]
    step = crank_nicolson(up, down, 0.0, dt)
    m1 = np.zeros_like(x)
    m2 = np.zeros_like(x)
    values = []
    for k in range(1, 4 * time_rate + 1):
        next_m1 = step(m1, x)
        m2 = step(m2, x * (m1 + next_m1))
        m1 = next_m1
        if k in (time_rate, 4 * time_rate):
            values.append(float(m2[len(x) // 2] / (k * dt)))
    return values


def radial_reference_row(bound: int, spatial_rate: int, time_rate: int) -> list[float]:
    import numpy as np

    ds = 1 / spatial_rate
    dt = 1 / time_rate
    s = np.arange(bound * spatial_rate) * ds

    def radial_step(m, killing):
        diffusion = 2 * s / ds**2
        drift = (m - s**2) / (2 * ds)
        up, down = diffusion + drift, diffusion - drift
        up[0], down[0] = m / ds, 0.0
        # The omitted neighbor at s=bound is fixed at zero.
        return crank_nicolson(up, down, killing, dt)

    first_step = radial_step(4, s / 2)
    second_step = radial_step(2, 0.0)
    first = np.zeros_like(s)
    second = np.zeros_like(s)
    values = []
    for k in range(1, 4 * time_rate + 1):
        next_first = first_step(first, 1.0)
        second = second_step(second, s * (first + next_first) / 2)
        first = next_first
        if k in (time_rate, 4 * time_rate):
            values.append(float(second[0] / (k * dt)))
    return values


def reference_grids(dimension: int):
    return REFERENCE_GRIDS if dimension == 1 else RADIAL_GRIDS


def reference(dimension: int = 1) -> list[list[float]]:
    row = reference_row if dimension == 1 else radial_reference_row
    rows = [row(*grid) for grid in reference_grids(dimension)]
    targets = (0.2377001678, 1.0718272959) if dimension == 1 else (0.2177469444, 0.8281226407)
    if any(abs(x - y) > 2e-7 for x, y in zip(rows[-1], targets, strict=True)):
        raise ValueError("reference drifted from the independently frozen values")
    if any(abs(x / y - 1) > 0.0015 for row in rows
           for x, y in zip(row, rows[-1], strict=True)):
        raise ValueError("reference grid and domain check failed")
    return rows


def native_positions(eta: float, dimension: int):
    import numpy as np
    from emergenz_knoten import core

    native_source = Path(__file__).resolve().parents[3] / "src"
    if not Path(core.__file__).resolve().is_relative_to(native_source):
        raise ValueError("native simulator was imported from outside the frozen src tree")
    config = core.SimulationConfig(
        steps=STEPS[-1], dim=dimension, epsilon=H, eta=eta, alpha=0.5,
        memory_mass=1.0, sigma_rep=1.0, sigma_att=1.0, amplitude_rep=1.0,
        amplitude_att=0.0, deposition_kernel="delta", memory_factor=1.0,
        max_memory=2, burn_in=0, sample_every=STEPS[0],
    )
    values = np.empty((len(PANEL_STARTS), COUNT, len(STEPS)))
    for panel, start in enumerate(PANEL_STARTS):
        for i in range(COUNT):
            result = core.simulate_finite_memory(config, seed=start + i)
            if not np.array_equal(result["sample_steps"], [64, 128, 192, 256]):
                raise ValueError("native sample schedule failed")
            if not np.array_equal(result["weights"], [0.5, 0.25]):
                raise ValueError("native cutoff or weight normalization changed")
            values[panel, i] = result["samples"][[0, -1], 0]
    if not np.isfinite(values).all():
        raise ValueError("native output was not finite")
    return values


def intervals(positions, *, free: bool):
    import numpy as np
    from scipy.stats import chi2, t

    observations = positions**2 / np.asarray(STEPS)
    mean = observations.mean(axis=1)
    if free:
        mean = mean / H**2
        quantiles = chi2.ppf([1 - ALPHA_TAIL, ALPHA_TAIL], COUNT)
        bounds = mean[..., None] * COUNT / quantiles
    else:
        width = t.ppf(1 - ALPHA_TAIL, COUNT - 1) * observations.std(axis=1, ddof=1)
        width /= COUNT**0.5
        bounds = np.stack((mean - width, mean + width), axis=-1)
    return {"mean": mean.tolist(), "intervals": bounds.tolist()}


def classify(bounds, reference_values, margin):
    import numpy as np

    limits = np.array(reference_values) * np.array([[1 - margin], [1 + margin]])
    low, high = limits
    bounds = np.asarray(bounds)
    if ((bounds[..., 0] >= low) & (bounds[..., 1] <= high)).all():
        return "pass"
    if ((bounds[..., 1] < low).all(axis=0) | (bounds[..., 0] > high).all(axis=0)).any():
        return "fail"
    return "inconclusive"


def run_native(output: Path, rows: list[list[float]], dimension: int = 1) -> None:
    import numpy as np
    import scipy

    root = Path(__file__).resolve().parents[3]
    changed = check_output(["git", "diff", "--name-only", BASE, "--", "src"], cwd=root)
    untracked = check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "--", "src"], cwd=root
    )
    if changed.strip() or untracked.strip():
        raise ValueError("the native src tree does not match the preregistered baseline")
    output.mkdir(parents=False, exist_ok=False)
    free = native_positions(0.0, dimension)
    np.save(output / "free_positions.npy", free, allow_pickle=False)
    free_result = intervals(free, free=True)
    result = {
        "base": BASE,
        "head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "numpy": np.__version__, "scipy": scipy.__version__, "h": H, "dimension": dimension,
        "steps": STEPS, "panel_starts": PANEL_STARTS, "count": COUNT,
        "reference_grids": reference_grids(dimension), "reference": rows, "free": free_result,
        "linear": [H**2 * (1 + (n - 1) * n * (2 * n - 1) / 6) / n for n in STEPS],
    }
    if classify(free_result["intervals"], [1, 1], 0.15) != "pass":
        result["outcome"] = "technical-inconclusive-free-control"
    else:
        critical = native_positions(4.0, dimension)
        np.save(output / "critical_positions.npy", critical, allow_pickle=False)
        result["critical"] = intervals(critical, free=False)
        result["outcome"] = classify(result["critical"]["intervals"], rows[-1], 0.20)
    pending = output / "summary.json.pending"
    with pending.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, allow_nan=False, indent=2)
        handle.write("\n")
    pending.replace(output / "summary.json")


def run_bounded(output: Path, dimension: int = 1) -> None:
    env = os.environ.copy()
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS", "NUMBA_NUM_THREADS"):
        env[key] = "1"
    run(
        [sys.executable, str(Path(__file__).resolve()), "--dimension", str(dimension),
         "--native-worker", str(output.resolve())],
        env=env, timeout=TIME_LIMIT_SECONDS, check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--reference-only", action="store_true")
    mode.add_argument("--native-approved-output", type=Path)
    mode.add_argument("--native-worker", type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--dimension", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    if args.reference_only:
        print(json.dumps({"grids": reference_grids(args.dimension),
                          "values": reference(args.dimension)}, indent=2))
    elif args.native_worker is not None:
        run_native(args.native_worker, reference(args.dimension), args.dimension)
    else:
        run_bounded(args.native_approved_output, args.dimension)


if __name__ == "__main__":
    main()
