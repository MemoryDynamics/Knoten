"""Preflight checks. No target trajectory read or run."""

from dataclasses import replace
from fractions import Fraction as Q

import numpy as np
import pytest

from experiments.current.reference import fifo_l3_brake as gate


def test_cone_bounds_exact():
    h = gate.HORIZON
    assert h == 2400
    # Common integer scale for geometric weights. No floating exponentiation.
    sums = []
    for m in (1, 3, 5):
        val = 0
        for a in range(h-1, 0, -1):
            val = 199*val + a**m*200**(h-1-a)
        sums.append(val)
    first, third, fifth = sums
    m3, m5 = Q(third, first*h**2), Q(fifth, first*h**4)
    assert Q(41, 1000) < m3 < Q(42, 1000) and m5 < Q(6, 1000)
    k, g, s = Q(11, 18), Q(101, 100), Q(101, 100)
    low, high = s*Q(30, 100), Q(68, 100)
    assert s**2 > 1+Q(1, 10)**2
    assert (1-(high*s)**2)*(1-(high*s)**2/2)-Q(7, 18) > 0
    assert g*(1-low**2*m3/(2*k)) > Q(1006, 1000)
    assert g*(1-(1-Q(7, 162))*high**2*m3/(2*k)+high**4*m5/(8*k)) < Q(996, 1000)


@pytest.mark.parametrize("gain", [0.5, 1.01])
def test_load_equation(gain):
    effective, gamma = gate.brake(gain)
    assert 0 < effective.eta < gate.CFG.eta and gamma > 0
    history = np.array([[0.3, 0.1], [0.15, -0.8], [-0.5, 0.2]])
    weights = np.array([0.3, 0.2, 0.1])

    def step(cfg):
        return gate.core.finite_memory_step(history[0], history, weights, cfg,
                                            rng=gate.Zero)-history[0]

    v = step(effective)
    force = -gamma*v
    np.testing.assert_allclose(v, step(gate.CFG)+gate.CFG.alpha*force, rtol=0., atol=1e-14)
    assert force@v < 0.
    assert effective == replace(gate.CFG, eta=effective.eta)


def test_control_envelope_and_work():
    prefix = np.column_stack((np.arange(4), np.zeros(4)))
    future = np.column_stack(([3.5, 4., 4.5, 5., 5.25, 5.5, 5.75, 6.], np.zeros(8)))
    stats = gate.blocks(prefix, future, 2., 4)
    assert gate.passive_check(stats)
    assert stats["work"] == [2., 0.5]
    stats["peaks"][1] = 0.26
    assert not gate.passive_check(stats)


def test_last_window_is_not_just_net_displacement():
    path = np.column_stack((np.zeros(10), 0.05*np.arange(10)))
    assert gate.cone(path)["entered"]
    assert not gate.cone(path*0.5)["entered"]
    assert not gate.cone(path*2.)["entered"]
    assert not gate.cone(path*0.)["entered"]
    path[4, 0] = 0.01
    assert not gate.cone(path)["entered"]
    path[4, 0] = 0.
    path[4] = path[3]
    assert not gate.cone(path)["entered"]
