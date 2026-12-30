"""Static and constructed-input tests; do not generate paired trajectories."""

import json

import numpy as np
import pytest

from experiments.current.reference import fifo_critical_pair_balance as gate


def test_preparation_and_three_distinct_ratios():
    for i, alpha in enumerate(gate.ALPHAS):
        state, cfg = gate.prepare(alpha, 12)
        a = np.arange(3)
        w = state.weights
        assert np.isclose(cfg.eta*(11/18)*(a @ w), 1.)
        assert np.isclose(gate.SOURCE[i], sum(w))
        assert np.isclose(gate.DELAY[i], (w @ (a*(a+1)))/(2*(w @ a)))
        np.testing.assert_allclose(np.diff(state.memory, axis=0)*12, [[0., -1/8]]*2)
    assert gate.BALANCED[0]/gate.BALANCED[1] == pytest.approx(700/481)


def crafted():
    n = 8
    t = np.linspace(0., 1., n+1)
    paths = np.zeros((n+1, 3, 2, 2))
    paths[:, :, :, 1] = t[:, None, None]/8
    paths[:, :, 1, 0] = 1.
    paths[:, 1:, 1, 0] += 0.1*t[:, None]**2
    paths[:, 2, 0, 0] -= 0.1*t**2*(481/700)
    return paths


def test_constructed_momentum_is_not_an_energy_pass():
    paths = crafted()
    row = gate.measure(paths, 8)
    assert row["balanced"] < 1e-12
    assert row["probe"] > row["source"] > 0.012
    assert row["one_way"] == pytest.approx(1.)
    assert row["energy"] > 0.02
    assert row["inferred_ratio"] == pytest.approx(700/481)
    json.dumps(row, allow_nan=False)
    paths[3, 1, 0, 1] += 0.01
    with pytest.raises(ArithmeticError):
        gate.measure(paths, 8)


def test_energy_formula_with_signed_work_and_transverse_motion():
    paths = crafted()[:, 2]
    v = gate.motion(paths)
    t = np.arange(9)
    r = 1+0.1*(1+481/700)*(t/8)**2
    change = (np.exp(-r*r/2)-3.5*np.exp(-r*r/18))-(np.exp(-0.5)-3.5*np.exp(-1/18))
    kinetic = (1+481/700)*(481/640)*(0.1*np.maximum(2*t-1, 0)/8)**2/2
    expected = abs(kinetic/(7/8*37/64)+change).max()/abs(change).max()
    assert gate.energy_error(paths, v) == pytest.approx(expected)
    v[-1, 0, 1] += 0.5
    assert gate.energy_error(paths, v) > expected


def test_classification_including_no_signal():
    coarse = dict(balanced=0.005, energy=0.03, probe=0.4, source=0.02, one_way=1.)
    fine = dict(coarse, balanced=0.002, energy=0.01)
    assert gate.verdict(coarse, fine) == "separated"
    assert gate.verdict({}, fine) == "weak-transfer"
    assert gate.verdict(coarse, dict(fine, energy=0.03)) == "balance-miss"
    assert gate.verdict(coarse, dict(fine, source=0.01)) == "not-separated"
    assert gate.verdict(coarse, dict(fine, balanced=0.004)) == "inconclusive"
