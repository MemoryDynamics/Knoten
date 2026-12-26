"""Synthetic controls for the L3 switch-off gate, without using its archive."""

import numpy as np
import pytest

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_switch_off import (
    EPS, HORIZON, RADIUS, THETA, classify, continue_path, forecast, measure,
)


def test_restart_matches_unbroken_short_native_path():
    cfg = core.SimulationConfig(dim=2, steps=17, max_memory=4, epsilon=0.1, alpha=0.4)
    rng = np.random.default_rng(413)
    history, filled = core.initialize_history(cfg)
    weights = core.exponential_memory_weights(cfg.alpha, len(history))
    path = np.zeros((18, 2))
    for n in range(17):
        x = core.finite_memory_step(path[n], history[:filled], weights[:filled], cfg, rng=rng)
        history, filled = core.update_history(history, x, filled)
        path[n+1] = x
    copy = path.copy()
    replay = np.random.default_rng(413)
    replay.normal(size=(9, 2))
    future = continue_path(path[:10], cfg, 8, replay)
    np.testing.assert_array_equal(future, path[10:])
    np.testing.assert_array_equal(copy, path)
    with pytest.raises(ValueError):
        continue_path(path[:3], cfg, 1, replay)


@pytest.mark.parametrize("sign", (-1, 1))
def test_motion_sign_and_boundary_of_held_out_block(sign):
    angle = sign*THETA*np.arange(2*HORIZON+1)+0.87
    path = RADIUS*np.column_stack((np.cos(angle), np.sin(angle))) + [1.2, -0.5]
    ideal = measure(path[0], path[1:], sign)
    assert classify(ideal) == "clock"
    assert max(ideal["late_residual"], ideal["forecast_error"]) < 1e-7
    assert classify(measure(path[0], path[1:], -sign)) == "off-orbit"
    # One step offset at the first held-out position changes exactly one velocity.
    path[HORIZON+1:, 0] += 2*EPS
    shifted = measure(path[0], path[1:], sign)
    assert shifted["forecast_error"] == pytest.approx(2/np.sqrt(HORIZON), abs=1e-8)
    assert shifted["late_residual"] == pytest.approx(
        2*np.sqrt((2+4*np.cos(THETA)**2)/HORIZON), abs=1e-8
    )
    assert shifted["early_residual"] == ideal["early_residual"]


def test_stillness_line_and_mixed_metrics_are_not_clocks():
    path = np.zeros((2*HORIZON, 2))
    assert classify(measure(np.zeros(2), path, 1)) == "motion-lost"
    path[:, 0] = 2*RADIUS*np.sin(THETA/2)*np.arange(1, len(path)+1)
    assert classify(measure(np.zeros(2), path, 1)) == "off-orbit"
    good = dict(speed_min=1., speed_max=1., turn_ratio=1., x_rms=1., shape=0.)
    assert classify(dict(good, late_residual=1., forecast_error=1.)) == "residual"
    assert classify(dict(good, late_residual=0., forecast_error=1.)) == "inconclusive"
    with pytest.raises(ValueError):
        forecast(path[:, 0], 10, THETA, 1)
