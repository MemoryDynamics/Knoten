"""Static and synthetic controls, without running the registered trajectory."""

from itertools import product

import numpy as np
import pytest
from scipy.integrate import quad

from experiments.current.reference import fifo_three_time_density_gate as gate


def test_preparation():
    x = gate.grid()
    assert x.shape == (200, 3) and np.unique(x, axis=0).shape == x.shape
    assert np.max(abs(x+x[::-1])) < 1e-12
    assert abs(abs(x[:, 0]).mean()/2-gate.wave_moment(0.)) < 1e-12

    def density(s):
        return (1+s*s)**2*np.exp(-s*s/2)/(6*np.sqrt(2*np.pi))

    assert abs(x[x[:, 0] > 0, 0].mean()/2-quad(lambda s: s*density(s), 0, np.inf)[0]) < 1e-12
    assert gate.curvature(gate.wave_moment(np.array([0., 0.25, 0.5]))) == pytest.approx(
        -0.04175189437, abs=1e-10)


def test_two_writers_and_null_control():
    zero = np.zeros((2, 3))
    assert not gate.evolve(zero, 3).any()
    points = np.array([[-1., 0., 0.], [1., 0., 0.]])
    path = gate.evolve(points, 3)
    assert np.max(abs(path+path[:, ::-1])) < 1e-14
    move = -2*(np.exp(-2)-7/18*np.exp(-2/9))*7/8/128**2
    assert abs(path[3, 0, 0]+1-move) < 1e-15
    with pytest.raises(ValueError):
        gate.measure(path)


def test_extrema_by_enumeration():
    raw = np.zeros((67, 2, 3))
    raw[:, 0, 0] = np.sin(np.arange(67))
    raw[:, 1, 0] = np.cos(np.arange(67))
    y = (4*raw[2:]+raw[1:-1])/5
    readings = gate.readout(raw, y)
    rates = []
    for ages in product(range(3), repeat=6):
        d = [sum(abs(raw[t+2-ages[2*i+j], j, 0])/4 for j in range(2))
             for i, t in enumerate([0, 32, 64])]
        rates.append(gate.curvature(d))
    assert gate.curvature(readings["favorable"]) == pytest.approx(min(rates))


def test_decision_controls():
    rates = dict(corrected=-0.004, favorable=-0.006, geometric=-0.005, reference=-0.04175)
    row = dict(rates=rates, speed_over_time=0.01, attraction=0.01, rest=0.0001, floor=-0.011)
    assert gate.verdict(row) == "separated"
    assert gate.verdict(dict(row, floor=-0.021)) == "unresolved"
    assert gate.verdict(dict(row, speed_over_time=0.061)) == "balance-miss"
    for key, value in (("corrected", -0.011), ("favorable", -0.012), ("geometric", -0.007)):
        assert gate.verdict(dict(row, rates={**rates, key: value})) == "balance-miss"
