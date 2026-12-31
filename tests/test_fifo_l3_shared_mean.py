"""Synthetic tests only. No target trajectory or seed is evaluated here."""

import numpy as np
import pytest

from emergenz_knoten.kernels import double_gaussian_gradient
from experiments.current.reference import fifo_l3_shared_mean as gate


HISTORY = np.array([[0.7, 0.3], [0.2, 0.4], [-0.8, 0.5]])
W = np.array([0.3, 0.2, 0.1])
CFG = gate.CFG


def test_matches_simultaneous_self_and_cross_reads():
    pair = np.stack((HISTORY, -HISTORY[::-1]))
    actual = gate.evolve(pair, W, CFG, True, 3)
    for heads in actual:
        expected = pair[:, 0].copy()
        for i, x in enumerate(pair[:, 0]):
            for history in pair:
                expected[i] -= CFG.eta/2 * double_gaussian_gradient(
                    x, history, W, sigma_rep=1., sigma_att=3.,
                    amplitude_rep=1., amplitude_att=3.5,
                )
        np.testing.assert_allclose(heads, expected, rtol=0., atol=1e-14)
        pair = np.concatenate((expected[:, None], pair[:, :-1]), axis=1)


def test_age_zero_survives_in_difference():
    step = gate.transverse(HISTORY[:1], W[:1], CFG)
    expected = 1 + CFG.eta*W[0]*(1-3.5/9)
    np.testing.assert_allclose(step, np.eye(2)*expected, rtol=0., atol=1e-15)


def test_translation_and_relative_product():
    pair = np.stack((HISTORY, HISTORY))
    initial = gate.evolve(pair, W, CFG, False, 3)
    synced = gate.evolve(pair, W, CFG, True, 3)
    np.testing.assert_allclose(synced, initial, rtol=0., atol=1e-14)
    base = np.concatenate((HISTORY[::-1], initial[:, 0]))
    predicted, area = gate.predict(base, W, CFG)
    assert np.isclose(np.prod(area), np.linalg.det(predicted))
    h = 1e-5
    for direction in np.eye(2):
        shift = h*np.stack((direction, -direction))
        perturbed = pair+shift[:, None]
        free = gate.evolve(perturbed, W, CFG, False, 3)
        np.testing.assert_allclose(free, initial+shift, rtol=0., atol=1e-14)
        # In a common field, changing the older relative offsets cannot
        # affect the first variation. The head difference is unchanged.
        for scale in (1., -3.):
            perturbed[:, 1:] = pair[:, 1:] + scale*shift[:, None]
            a, b = gate.evolve(perturbed, W, CFG, True, 3)[-1]
            np.testing.assert_allclose((a-b)/(2*h), predicted@direction, rtol=0., atol=1e-9)


@pytest.mark.parametrize("scale,det,err,expected", [
    (1001., 1.01, 0., "expansion"),
    (1001., 1.009, 0., "inconclusive"),
    (1000., 1.01, 0., "inconclusive"),
    (0.95, 0.9, 0., "contraction"),
    (1001., 1.01, 0.02, "inconclusive"),
])
def test_verdict(scale, det, err, expected):
    matrix = scale*np.eye(2)
    result = gate.classify(matrix, np.array([det]), matrix*(1+err))
    assert result["outcome"] == expected
