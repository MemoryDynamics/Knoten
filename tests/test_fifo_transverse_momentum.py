"""Tiny static checks and constructed controls, not the registered grid."""

import json

import numpy as np
import pytest

from experiments.current.reference import fifo_transverse_momentum as gate


def test_window_and_factorization():
    s, z, points = gate.grid(3, 2, 1.)
    pred = gate.prediction(s, z)
    np.testing.assert_allclose(gate.theta(s), [0., 0.5, 1.], atol=1e-14)
    d = points[:, None]-points
    sq = np.sum(d*d, axis=-1)
    ds = d[..., 0]
    f = ds*(np.exp(-sq/2)-(7/18)*np.exp(-sq/18))
    rate = np.mean(gate.theta(points[:, 0])*f.sum(axis=1))*0.7/(len(points)-1)
    assert rate == pytest.approx(pred["cold"])
    assert rate > -pred["attraction"]
    assert np.exp(-np.sum(d[..., 1:]**2, axis=-1)/18).mean() == pytest.approx(pred["overlap"])


@pytest.mark.parametrize("speed", [0., 0.0625])
def test_one_write_matches_separate_self_and_foreign_sums(speed):
    _, _, points = gate.grid(3, 2, 1.)
    trace = gate.observe(points, speed)
    old = trace[:, :3]
    assert np.array_equal(old, gate.histories(points, speed))
    for i, current in enumerate(old[:, 0]):
        diff = current-old
        sq = (diff*diff).sum(axis=-1)
        w = (np.exp(-sq/2)-7/18*np.exp(-sq/18))*[0.5, 0.25, 0.125]
        response = (w[..., None]*diff).sum(axis=1)
        other = np.delete(response, i, axis=0).mean(axis=0)
        expected = current+(36/11)*response[i]+other/256**2
        np.testing.assert_allclose(trace[i, 3], expected, atol=1e-14, rtol=0.)
    row = gate.measure(trace, points, speed)
    assert row["transport"] >= 0.
    json.dumps(row, allow_nan=False)
    trace[0, 2, 0] += 0.01
    with pytest.raises(ArithmeticError):
        gate.measure(trace, points, speed)


def test_decision_cases():
    cold = dict(force=0., transport=0., rate=0., allowance=0.)
    moving = dict(force=0., transport=1., rate=1., allowance=1.)
    pred = dict(cold=0., quantum_floor=4., attraction=0.1, kinetic=1.)
    assert gate.verdict([cold, moving], pred) == "separated"
    assert gate.verdict([cold, moving], dict(pred, cold=1.)) == "balance-miss"
    assert gate.verdict([cold, moving], dict(pred, quantum_floor=1.)) == "unresolved"
    assert gate.verdict([cold, moving], dict(pred, kinetic=2.)) == "transport-miss"
    assert gate.verdict([cold, dict(moving, force=-1., rate=0.)], pred) == "masked"
