"""Native check of the exact one-sided four-cycle at H=3."""

from __future__ import annotations

import argparse
import json
from math import atanh, exp, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_pair_flip_obstruction import (
    BASE,
    finite_difference,
    validate_source,
)


FRACTION = 1 / 16


def branch(s):
    if not 0 < s < sqrt(1/3):
        raise ValueError("the split fraction must give two positive chords and 0 < q < 1")
    m = sqrt(2 * atanh(s) / s)
    a, b = m * (1 + s), m * (1 - s)
    odd_gain = exp((a*a + b*b) / 4)
    even_gain = exp((a-b)**2 / 2)
    return a, b, odd_gain, even_gain


def audit(root):
    validate_source(root)
    a, b, odd_gain, even_gain = branch(FRACTION)
    q = even_gain / odd_gain
    weights = core.exponential_memory_weights(1-q, 3, memory_mass=1.0)
    eta = odd_gain / weights[1]
    config = core.SimulationConfig(
        dim=2, eta=eta, epsilon=0.0, alpha=1-q, memory_mass=1.0,
        sigma_rep=1.0, sigma_att=1.0, amplitude_rep=0.0, amplitude_att=1.0,
        deposition_kernel="delta", max_memory=3,
    )
    rng = np.random.default_rng(0)

    def step(state):
        x = core.finite_memory_step(state[0], state, weights, config, rng=rng)
        return core.update_history(state.copy(), x, len(state))[0]

    sites = np.column_stack(([0.0, a, 0.0, b], np.zeros(4)))
    across = [1, 3, 5]
    along = [0, 2, 4]
    product = np.eye(3)
    write_error = 0.0
    off_block = 0.0
    for k in range(4):
        state = sites[(k - np.arange(3)) % 4]
        expected = sites[(k + 1 - np.arange(3)) % 4]
        write_error = max(write_error, float(np.max(np.abs(step(state) - expected))))
        matrix = finite_difference(step, state)
        off_block = max(off_block, float(np.max(np.abs(matrix[np.ix_(along, across)]))),
                        float(np.max(np.abs(matrix[np.ix_(across, along)]))))
        product = matrix[np.ix_(across, across)] @ product
    vals = np.linalg.eigvals(product)
    vals = vals[np.argsort(vals.real)]
    multiplier = float(vals[-1].real)
    formula = even_gain**2
    neutrality = float(np.max(np.abs(vals[:2] - 1)))
    if write_error > 1e-12 or off_block > 1e-8 or neutrality > 1e-8:
        raise ValueError("the write symmetry or transverse neutrality control failed")
    matches = abs(multiplier - formula) <= 1e-8 and abs(vals[-1].imag) <= 1e-8
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "base": BASE, "numpy": np.__version__, "split_fraction": FRACTION,
            "sites": sites[:, 0].tolist(), "q": q, "eta": eta,
            "max_native_write_error": write_error, "max_off_block_error": off_block,
            "max_transverse_neutral_error": neutrality, "formula_transverse_return": formula,
            "native_transverse_return": multiplier,
            "outcome": "one-sided-branch-pass" if matches and multiplier >= 1.025 else "inconclusive"}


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
