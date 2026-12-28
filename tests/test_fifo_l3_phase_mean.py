"""Synthetic orientation, normalization and falsification controls."""

import numpy as np
import pytest

from experiments.current.reference import fifo_l3_phase_mean as gate


@pytest.mark.parametrize("sign", (-1, 1))
def test_frame(sign):
    origin = np.array([4., -1.])
    normal = np.array([0.6, 0.8])
    history = np.array([origin+gate.RADIUS*gate.rotation(-sign*n*gate.THETA)@normal
                        for n in range(10)])
    center, tangent, deviation = gate.geometry(history, sign)
    np.testing.assert_allclose(center, origin, rtol=0., atol=1e-12)
    np.testing.assert_allclose(tangent, sign*np.array([-0.8, 0.6]), rtol=0., atol=1e-12)
    assert deviation < 1e-12


def test_duplicate_and_global_rotation():
    history = np.array([[0.7, 0.3], [0.2, 0.4], [-0.8, 0.5]])
    args = history, np.array([0.3, 0.2, 0.1]), np.zeros(2), np.array([0., 1.])
    a, f = gate.read(*args, (0.,))
    b, g = gate.read(*args, (0., 0.))
    np.testing.assert_allclose(b, a[[0, 0]], rtol=0., atol=1e-14)
    np.testing.assert_allclose(g, f[[0, 0]], rtol=0., atol=1e-14)
    c, u = gate.read(*args, (0., 1.))
    d, v = gate.read(*args, (2., 3.))
    np.testing.assert_allclose(d, c@gate.rotation(2.).T, rtol=0., atol=1e-14)
    np.testing.assert_allclose(v, u, rtol=0., atol=1e-14)


def test_lone_newest_slot_has_zero_mean_torque():
    for angles in gate.ANGLES:
        _, forward = gate.read(np.array([[0.8, 0.]]), np.ones(1), np.zeros(2),
                               np.array([0., 1.]), angles)
        assert abs(forward.mean()) < 1e-14


def test_bound_and_applicability():
    values = np.array([1., 1., 0.9997, 0.9991, 0.9988, 0.9988])
    np.testing.assert_allclose(gate.measure(values, 0.)["ratios"], [0.0012]*4)
    assert gate.measure(values, 0.)["outcome"] == "loss"
    assert gate.measure(values, 0.00005)["outcome"] == "inconclusive"
    values[-1] = 1.
    assert gate.measure(values, 0.)["outcome"] == "conflict"
