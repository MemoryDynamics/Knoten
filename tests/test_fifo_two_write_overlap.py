"""Synthetic controls only. No access to L3 trajectories."""

from dataclasses import replace

import numpy as np
import pytest

from emergenz_knoten import core
from experiments.current.reference.fifo_two_write_overlap import (
    CONFIG, EPS, GAP, HORIZON, contrasts, density_change, first_turn, residuals, shifts,
)


def test_trigger_uses_first_even_reversal_without_lookahead():
    x = np.array([3., 0., 2., 0., 1., 0., 2., 0., -3.])
    assert first_turn(x, 4, 4) is None
    assert first_turn(x, 4, 8) == first_turn(x[:7], 4, 6) == 6
    x[6] = 1.
    assert first_turn(x, 4, 6) == 6


@pytest.mark.parametrize("sign", (-1, 1))
def test_two_writes_against_direct_sums_including_expiry(sign):
    x = np.array([0.95, 0.])
    for control in (False, True):
        h = shifts(sign, control)
        low, high = contrasts(x, h)
        ages = np.arange(HORIZON+GAP+1)[:, None] - np.array([0, GAP])
        weights = CONFIG.alpha*(1-CONFIG.alpha)**ages * ((ages >= 0) & (ages < HORIZON))
        for j in (1, 2):
            change = np.exp(-1j*j*(x+h)) - np.exp(-1j*j*x)
            rms = CONFIG.alpha*np.sqrt(-np.expm1(-(EPS*j)**2))
            reads = abs(weights @ change)/rms
            assert reads[-1] == 0.
            assert (max(reads) if j == 1 else reads[GAP]) == pytest.approx(
                low if j == 1 else high, abs=1e-9
            )
        if control:
            assert low > 1.05 and high < 1.
        else:
            assert low < 0.95 and high > 1.05
    assert contrasts(np.zeros(2), shifts(sign))[1] < 1.


def test_density_includes_tail_and_matches_forward_native_path():
    config = replace(CONFIG, steps=20, max_memory=4, epsilon=0.01)
    history, filled = core.initialize_history(config)
    horizon = len(history)
    w = core.exponential_memory_weights(config.alpha, horizon, memory_mass=config.memory_mass)
    path = np.zeros((config.steps+1, 2))
    rng = np.random.default_rng(42)
    for n in range(config.steps):
        path[n+1] = core.finite_memory_step(path[n], history[:filled], w[:filled], config, rng=rng)
        history, filled = core.update_history(history, path[n+1], filled)
    a = residuals(path, horizon+1, config.steps, config)
    np.testing.assert_allclose(a, np.random.default_rng(42).normal(size=(20, 2))[horizon:],
                               atol=1e-13, rtol=0.)
    altered = path.copy()
    altered[[8, 11], 0] += config.epsilon * np.array([-0.75, 1.])
    b = residuals(altered, horizon+1, config.steps, config)
    assert b[15-5, 0] != a[15-5, 0]
    np.testing.assert_array_equal(b[16-5:], a[16-5:])
    direct = -0.5 * (np.sum(b**2)-np.sum(a**2))
    changed = [residuals(p, 8, 11+horizon, config) for p in (path, altered)]
    log_ratio, norm = density_change(*changed)
    assert log_ratio == pytest.approx(direct, abs=1e-12)
    assert norm == pytest.approx(np.linalg.norm(a-b))
    assert density_change(b, a)[0] == pytest.approx(-log_ratio)
    assert density_change(a, a) == (0., 0.)
    with pytest.raises(ValueError):
        residuals(path, 3, 10, config)
