"""Synthetic checks of population accounting, variation and block averages."""

from itertools import product
import json

import numpy as np
import pytest

from experiments.current.reference import fifo_source_blocks as gate


def synthetic():
    a = np.arange(18).reshape(3, 3, 2)
    state = np.sin(a)*0.3
    weights = np.array([[0.2, 0.1, 0.1], [0.6, 0.3, 0.02], [0.1, 0.1, 0.05]])
    return state, weights, np.array([0.11, 0.22, 0.31])


@pytest.mark.parametrize("counts", [[1, 3, 2], [1, 0, 3]])
def test_grouping_matches_explicitly_labelled_heads(counts):
    old, weights, gains = synthetic()
    n = 6
    grouped = gate.evolve(old, weights, gains, counts, n)
    index = np.repeat(np.arange(3), counts)
    state = old[index]
    for heads in grouped[1:]:
        d = state[:, None, :1]-state[None, :, :]
        r2 = (d*d).sum(axis=-1)
        w = weights[index]*(np.exp(-r2/2)-7/18*np.exp(-r2/18))
        push = (w[..., None]*d).sum(axis=2)
        nxt = state[:, 0].copy()
        for i, j in product(range(len(state)), repeat=2):
            scale = gains[index[i]] if i == j else 1/(n*n*(len(state)-1))
            nxt[i] += scale*push[i, j]
        np.testing.assert_allclose(heads[index], nxt, atol=1e-14, rtol=0.)
        state = np.concatenate((nxt[:, None], state[:, :-1]), axis=1)


def test_tangent_accounts_for_marks_and_membership():
    old, weights, gains = synthetic()
    tangent = np.cos(np.arange(18).reshape(old.shape))
    n = 7
    eps = 1e-5

    def change(z):
        return [1, 2*(1-z), 2*(1+z)]

    plus, minus = [gate.evolve(old+z*tangent, weights, gains, change(z), n)[1]
                   for z in (eps, -eps)]
    derivative = gate.variation(old, tangent, weights, gate.coefficients(change(0), gains, n),
                                np.tile([0., -0.5, 0.5], (3, 1))/n**2)
    np.testing.assert_allclose(derivative, (plus-minus)/(2*eps), atol=1e-9, rtol=0.)


def test_slope_uses_full_balanced_history():
    old, weights, gains = synthetic()
    def trace(z):
        return gate.evolve(old, weights, gains, [1, 2*(1-z), 2*(1+z)], 9)
    beta = gate.slope(old, weights, gains, trace(0.), 4, 9)
    eps = 1e-5
    def speed(z):
        return 9*np.diff(trace(z)[-2:, 0, 0])[0]
    assert beta == pytest.approx((speed(eps)-speed(-eps))/(2*eps), abs=1e-8)


def test_exact_block_probabilities_and_signal_thresholds():
    s = np.linspace(-1., 1., 65)
    spreads = [gate.spread(-0.1*s, -0.1, b) for b in (1, 4, 16, 64)]
    for row in spreads:
        assert row["rms"] == pytest.approx(0.1/np.sqrt(row["blocks"]))
        assert row["linear_rms_error"] == 0.
    with pytest.raises(ValueError):
        gate.spread(s, 1., 3)
    case = dict(slope=-0.1, spreads=spreads)
    json.dumps(case, allow_nan=False)
    assert gate.verdict([case]) == "block-scaling"
    assert gate.verdict([dict(case, slope=0.)]) == "weak"
    assert gate.verdict([dict(case, spreads=spreads[:2])]) == "not-separated"
    spreads[1]["linear_rms_error"] = 0.01
    assert gate.verdict([case]) == "nonlinear"
