"""Static and synthetic checks only, no target trajectories or reference solution."""

import json

import numpy as np
import pytest

from experiments.current.reference import fifo_critical_initial_shift as gate


def test_unordered_marginals_and_projected_label_permutation():
    n = 16
    one, two, _, _ = gate.prepare(n)
    gate.check_preparation(one, two, n)
    assert not np.array_equal(one, two)
    assert np.array_equal(one[:, 0], two[gate.ORDER, 0])
    y1, u1 = gate.coordinates(one, n)
    y2, u2 = gate.coordinates(two, n)
    np.testing.assert_array_equal(y1, y2)
    assert not np.allclose(u1, u2)
    np.testing.assert_allclose(u1, u2[gate.ORDER], atol=1e-14)
    two[[1, 2], 2] = two[[2, 1], 2]
    with pytest.raises(ValueError):
        gate.check_preparation(one, two, n)


def test_exact_position_shift_identity():
    past = np.sin(np.arange(24)).reshape(4, 3, 2)
    current = np.cos(np.arange(8)).reshape(4, 1, 2)
    y0, _ = gate.coordinates(past, 8)
    y1, u = gate.coordinates(np.concatenate((current, past[:, :2]), axis=1), 8)
    np.testing.assert_allclose(y1-y0, u/8, rtol=0., atol=1e-15)


def test_variation_includes_source_and_reader():
    x = np.array([0.3, 1.5, 0.9, -1.])
    y = np.array([-0.5, 0.1, 0.2, 1.])
    _, tangent = gate.force_and_variation(x, y)
    eps = 1e-5
    plus, minus = [gate.force_and_variation(x+s*y, y)[0] for s in (eps, -eps)]
    np.testing.assert_allclose(tangent, (plus-minus)/(2*eps), atol=1e-10, rtol=0.)
    assert abs(tangent @ (gate.W*gate.DELAY)) < 1e-15


def test_third_moment_and_early_coefficient():
    def derivative(x):
        return (1-x*x)*np.exp(-x*x/2)-(7/18)*(1-x*x/9)*np.exp(-x*x/18)

    eps = 0.0005
    third = (derivative(1+eps)-2*derivative(1)+derivative(1-eps))/eps**2
    offsets = -0.4*np.array([-3, 0, 3])-0.3*np.array([0, 7, -7])
    prediction = -third*np.sum(offsets**3)/(6*12*8**3)
    assert prediction == pytest.approx(gate.early_coefficient(), rel=1e-6)


def test_synthetic_contrast_and_decision():
    n = 16
    prediction = np.linspace(1., 4., 4)*0.0001
    paths = np.zeros((3, n+1, 4, 2))
    paths[0, 2, 0, 0] = gate.early_coefficient()/n**5
    paths[0, 4::4, 0, 0] = prediction/n
    paths[1] = -paths[0]
    paths[2] = paths[0][:, gate.ORDER]
    row = gate.measure(paths, n, prediction)
    json.dumps(row, allow_nan=False)
    assert gate.verdict([row, row], prediction) == "shift"
    assert gate.verdict([row, dict(row, null=1.)], prediction) == "unresolved"
    assert gate.verdict([row, dict(row, second=0.)], prediction) == "early-miss"
    assert gate.verdict([row, dict(row, error=0.1)], prediction) == "late-miss"
    assert gate.verdict([row, dict(row, error=0.00001)], prediction) == "inconclusive"
    paths[2, -1, 1, 0] += 1.
    with pytest.raises(ArithmeticError):
        gate.measure(paths, n, prediction)
