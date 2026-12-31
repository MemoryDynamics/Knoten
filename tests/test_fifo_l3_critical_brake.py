"""Critical brake preflight: synthetic histories only."""

import numpy as np
import pytest

from experiments.current.reference import fifo_l3_critical_brake as gate


def test_two_slots():
    assert gate.cubic_rate(np.array([0.3, 0.1])) == pytest.approx((155/324)/(11/18))


def test_slow_projection_on_noncollinear_history():
    velocities = np.array([[0.013, 0.024], [0.02, 0.01], [0.002, 0.012]])
    w = np.array([0.3, 0.2, 0.1])
    mu = w @ np.arange(1, 4)
    p = np.cumsum(w[::-1])[::-1]/mu
    back = np.cumsum(p[::-1])[::-1]
    d = np.cumsum(velocities, axis=0)
    sq = np.sum(d*d, axis=1)
    c = np.exp(-sq/2)-(7/18)*np.exp(-sq/18)
    nxt = (w*c)@d / ((11/18)*mu)
    defect = (w*(1-c/(11/18)))@d / mu
    new = np.vstack((nxt, velocities[:-1]))
    np.testing.assert_allclose(back@(new-velocities), -defect, rtol=0., atol=1e-16)


def test_rate_and_work_counterexamples():
    h = 50
    v = np.column_stack((1/np.sqrt(20+2*np.arange(1, 10*h+1)), np.zeros(10*h)))
    stats = gate.compare(v, h, 3., 1.)
    assert stats["slope"] == pytest.approx(1.)
    assert stats["forecast_ok"]
    v[5*h:] *= -1
    assert not gate.compare(v, h, 3., 1.)["forecast_ok"]
    assert not gate.compare(np.ones_like(v), h, 3., 1.)["forecast_ok"]
    assert not gate.compare(np.zeros_like(v), h, 3., 1.)["forecast_ok"]


def test_cone_without_lower_speed_gate():
    window = np.column_stack((np.arange(10)*1e-7, np.zeros(10)))
    info = gate.cone(window)
    assert not info["entered"] and gate.inside(info)
    assert not gate.inside(gate.cone(window*0))
    assert not gate.inside(dict(info, side_margin=0.))
    assert not gate.inside(dict(info, max_speed=0.68))


def test_conclusions_do_not_mix_entry_and_forecast():
    row = dict(critical_cone=True, forecast_ok=True)
    assert gate.verdict([row]) == "critical-tail"
    assert gate.verdict([row, dict(row, forecast_ok=False)]) == "finite-window-miss"
    assert gate.verdict([row, dict(row, critical_cone=False)]) == "entry-unresolved"
