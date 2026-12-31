"""Native linear check of the transverse obstruction at an alternating FIFO flip."""

from __future__ import annotations

import argparse
import json
from math import exp, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core


BASE = "9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef"
DELTA = 1e-6


def parity_resonance(weights):
    """Coefficients of the longitudinal and transverse read at a formal flip."""
    odd_one = sum(weights[1::4])
    odd_three = sum(weights[3::4])
    even_two = sum(weights[2::4])
    difference = odd_one - odd_three
    if difference <= 0 or even_two <= 0:
        raise ValueError("a longitudinal resonance needs both age classes")
    return odd_one / (difference * even_two), -1 / difference, 1 / (odd_one + odd_three)


def transverse_derivative_at_minus_one(weights):
    a, _, b_perp = parity_resonance(weights)
    return 1 + sum(j * w * (b_perp if j % 2 else -a) for j, w in enumerate(weights))


def scalar_companion(weights, even, odd):
    age = np.arange(1, len(weights))
    coefficients = np.asarray(weights[1:]) * np.where(age % 2, odd, even)
    matrix = np.eye(len(weights), k=-1)
    matrix[0] = np.r_[1 - np.sum(coefficients), coefficients]
    return matrix


def reference_parameters():
    def residual(q):
        p = q*q
        return exp(-1 / (1 - p)) - q * (1 - p) / (1 + p)

    lo, hi = 0.25, 0.5
    if not residual(lo) > 0 > residual(hi):
        raise ValueError("the fixed analytic bracket failed")
    for _ in range(60):
        q = (lo + hi) / 2
        if residual(q) > 0:
            lo = q
        else:
            hi = q
    q = (lo + hi) / 2
    alpha = 1 - q
    weights = core.exponential_memory_weights(alpha, 4, memory_mass=1.0)
    eta = 1 / (q * (weights[1] - weights[3]))
    return q, sqrt(2 / (1 - q*q)), eta, weights, residual(q)


def finite_difference(step, state):
    offsets = DELTA * np.eye(state.size).reshape((state.size, *state.shape))
    return np.column_stack([
        (step(state + offset) - step(state - offset)).ravel() / (2 * DELTA)
        for offset in offsets
    ])


def validate_source(root):
    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("native core must come from the frozen source tree")
    for cmd in (["diff", "--name-only", BASE, "--", "src"],
                ["ls-files", "--others", "--exclude-standard", "--", "src"]):
        if check_output(["git", *cmd], cwd=root).strip():
            raise ValueError("native source differs from the frozen baseline")


def audit(root):
    validate_source(root)
    q, distance, eta, weights, root_residual = reference_parameters()
    config = core.SimulationConfig(
        dim=2, eta=eta, epsilon=0.0, alpha=1-q, memory_mass=1.0,
        sigma_rep=1.0, sigma_att=1.0, amplitude_rep=0.0, amplitude_att=1.0,
        deposition_kernel="delta", max_memory=4,
    )
    rng = np.random.default_rng(0)

    def step(state):
        out = state.copy()
        x = core.finite_memory_step(state[0], state, weights, config, rng=rng)
        return core.update_history(out, x, len(out))[0]

    state = np.column_stack((distance / 2 * np.array([1., -1., 1., -1.]), np.zeros(4)))
    a, b, b_perp = parity_resonance(weights)
    axis = np.arange(0, state.size, 2)
    transverse = axis + 1
    expected = np.zeros((state.size, state.size))
    expected[np.ix_(axis, axis)] = scalar_companion(weights, a, b)
    expected[np.ix_(transverse, transverse)] = scalar_companion(weights, a, b_perp)
    error = max(float(np.max(np.abs(step(state) + state))),
                float(np.max(np.abs(step(-state) - state))))
    positive = finite_difference(step, state)
    negative = finite_difference(step, -state)
    jacobian_error = max(float(np.max(np.abs(mat - expected))) for mat in (positive, negative))
    if error > 1e-12 or abs(root_residual) > 1e-12 or jacobian_error > 1e-8:
        raise ValueError("exact alternation or native Jacobian consistency control failed")
    ret = negative @ positive
    return_axis = ret[np.ix_(axis, axis)]
    return_cross = ret[np.ix_(transverse, transverse)]
    longitudinal_error = float(np.min(np.abs(np.linalg.eigvals(return_axis) + 1)))
    transverse_radius = float(np.max(np.abs(np.linalg.eigvals(return_cross @ return_cross))))
    derivative = float(transverse_derivative_at_minus_one(weights))
    ok = longitudinal_error <= 1e-8 and transverse_radius >= 1.30 and derivative < 0
    return {
        "head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "base": BASE, "numpy": np.__version__, "q": q, "separation": distance, "eta": eta,
        "q_equation_residual": root_residual, "alternating_write_error": error,
        "max_native_jacobian_error": jacobian_error, "longitudinal_two_write_minus_one_error": longitudinal_error,
        "transverse_characteristic_derivative": derivative, "transverse_four_write_spectral_radius": transverse_radius,
        "outcome": "flip-obstruction-pass" if ok else "inconclusive",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    result = audit(Path(__file__).resolve().parents[3])
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
