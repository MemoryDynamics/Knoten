"""Synthetic tests for the two-site diagnostic, without target reads."""

import numpy as np
import pytest

from experiments.current.reference import fifo_l3_two_reads as gate


@pytest.mark.parametrize("sign", (-1, 1))
def test_prefix_center(sign):
    t = sign*gate.THETA*np.arange(gate.LAG+1)+0.4
    prefix = [4., -3.] + np.column_stack((np.cos(t), np.sin(t)))
    np.testing.assert_allclose(gate.center_before(prefix, sign), [4., -3.], atol=1e-14, rtol=0.)


def test_disjoint_and_proportional():
    x = np.array([0., 1., 1., 0.])
    assert gate.score(x, 1-x) == 0.
    assert gate.score(x, 3*x) == 2.
    with pytest.raises(ValueError):
        gate.score(x, 0*x)


def test_history_includes_newest_and_excludes_expired(monkeypatch):
    monkeypatch.setattr(gate, "HORIZON", 3)
    monkeypatch.setattr(gate, "COUNT", 2)
    monkeypatch.setattr(gate, "LAG", 1)
    path = np.arange(12).reshape(6, 2)/7
    path[0] = np.nan
    w = np.array([0.3, 0.1, 0.05])
    values = gate.read_trace(path, np.zeros(2), w)
    for i, t in enumerate((3, 4, 5)):
        for j, site in enumerate(([-gate.RADIUS, 0.], [gate.RADIUS, 0.])):
            sq = ((path[t-np.arange(3)]-site)**2).sum(axis=1)
            assert values[i, j] == pytest.approx(w @ (3.5*np.exp(-sq/18)-np.exp(-sq/2)))


def test_harmonic_magnitude_and_order():
    assert (gate.COUNT, gate.LAG) == (1589, 397)
    np.testing.assert_allclose(gate.circle_prediction(), [1.000196494, 0.999883423, 1.000196491],
                               atol=1e-8, rtol=0.)


def test_lag_and_verdict(monkeypatch):
    monkeypatch.setattr(gate, "COUNT", 4)
    monkeypatch.setattr(gate, "LAG", 1)
    x = np.array([1., 2., 1., 2., 1.])
    y = 3-x
    prediction = np.array([10/9, 8/9, 10/9])
    trace = np.column_stack((x, y))
    assert gate.metrics(trace, prediction)["outcome"] == "spatial-contrast"
    assert gate.metrics(trace, prediction+0.001)["outcome"] == "inconclusive"
    assert gate.metrics(np.column_stack((x, x)), prediction)["outcome"] == "sign-conflict"
    with pytest.raises(ValueError):
        gate.metrics(trace-1, prediction)
