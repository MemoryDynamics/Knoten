"""Constructed single-step controls, not on-orbit interventions or photon counts."""

from itertools import product
from math import exp

import numpy as np
import pytest

from emergenz_knoten import core


def step(a, b):
    config = core.SimulationConfig(
        dim=1, epsilon=0., eta=1., alpha=0.5, max_memory=3, amplitude_att=0.
    )
    history = np.array([[0.], [1.+a], [-1.-b]])
    weights = core.exponential_memory_weights(config.alpha, core.memory_horizon(config))
    return core.finite_memory_step(history[0], history, weights, config,
                                   rng=np.random.default_rng(42))[0]


def test_two_prepared_addresses_give_full_parity_without_motion_between_them():
    f0, f1 = exp(-0.5), 2*exp(-2)
    center = -(f0+f1)/16
    threshold = (f0-f1)/8
    x = np.array([[step(a, b) for b in (0, 1)] for a in (0, 1)])
    assert np.max(abs(x)) < 1.
    for a, b in product((0, 1), repeat=2):
        assert (abs(x[a, b]-center) > threshold) == (a != b)
    signs = np.array([[1., -1.], [-1., 1.]])
    assert np.sum(signs*x) == pytest.approx(0., abs=1e-15)
    assert np.sum(signs*x**2) == pytest.approx(-(f0-f1)**2/16)
    for fixed in (0, 1):
        for one_bit in (x[[fixed, fixed], :], x[:, [fixed, fixed]]):
            assert np.sum(signs*(abs(one_bit-center) > threshold)) == 0.


def test_double_contact_bound_exhausts_adaptive_binary_decisions():
    # First contact is A. The choice to query B can depend on A, not on B.
    for ask in product((False, True), repeat=2):
        for outputs in product((0, 1), repeat=4):
            values = np.reshape(outputs, (2, 2)).copy()
            for a in range(2):
                if not ask[a]:
                    values[a, 1] = values[a, 0]
            contrast = abs(values[0, 0]-values[0, 1]-values[1, 0]+values[1, 1])/2
            assert contrast <= sum(ask)/2
