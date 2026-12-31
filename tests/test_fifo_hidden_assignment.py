"""Static and synthetic controls only, no target trajectories."""

import numpy as np
import pytest

from experiments.current.reference import fifo_hidden_assignment as gate


def test_only_the_ownership_changes():
    cases = [gate.prepare(case, 16)[0] for case in gate.CASES]
    base = cases[0]
    for state in cases:
        np.testing.assert_array_equal(gate.cloud(state), gate.cloud(base))
        np.testing.assert_array_equal(state[:, :2], base[:, :2])
        np.testing.assert_array_equal(state[0], base[0])
    assert len({state.tobytes() for state in cases}) == 4
    np.testing.assert_array_equal(cases[2][1:3, 2], base[[2, 1], 2])
    np.testing.assert_array_equal(cases[2][3:, 2], base[3:, 2])
    # Different physical points must not compare equal after sorting.
    base[1, 2, 1] += 0.1
    assert not np.array_equal(gate.cloud(cases[2]), gate.cloud(base))


def test_coefficient_from_central_differences():
    def force(x):
        return x*(np.exp(-x*x/2)-7/18*np.exp(-x*x/18))

    h = 0.0005
    def total(width):
        return force(1+width)+force(1-width)

    expected = (total(h/5)-total(h))/(h*h*256)
    assert gate.leading() == pytest.approx(expected, rel=1e-6)
    assert gate.leading() > 0.


def test_controlled_verdict():
    n = 6
    paths = np.zeros((4, n+1, 5, 2))
    paths[2, 2, 0, 0] = gate.leading()/n**4
    paths[2, -1, 0, 0] = 0.012
    paths[3, :, 0, 0] = -paths[2, :, 0, 0]
    row = gate.measure(paths, n)
    assert gate.verdict(row) == "retained"
    assert gate.verdict(dict(row, scaled=-row["scaled"])) == "second-miss"
    assert gate.verdict(dict(row, final_speed=0.)) == "early-only"
    assert gate.verdict(dict(row, final_speed=-0.01)) == "reversed"
    for case, t in [(2, 1), (0, 4), (3, 5)]:
        invalid = paths.copy()
        invalid[case, t, 0, 0] += 0.1
        with pytest.raises(ArithmeticError):
            gate.measure(invalid, n)
