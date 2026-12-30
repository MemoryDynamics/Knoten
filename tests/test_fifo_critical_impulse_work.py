"""Small constructed checks only, no L3 trajectory or archive."""

from dataclasses import replace

import numpy as np
import pytest

from experiments.current.reference import fifo_critical_impulse_work as gate


def setup():
    cfg = replace(gate.CFG, alpha=0.25, eta=8., max_memory=4)
    w = 0.25*0.75**np.arange(4)
    return w, gate.ports(w, cfg)


def test_same_free_path_and_different_probe():
    w, (a, b) = setup()
    old = np.column_stack((np.arange(4)*0.1, np.cos(np.arange(4))))
    np.testing.assert_allclose(gate.run(old, w, a, 16), gate.run(old, w, b, 16),
                               atol=1e-14, rtol=0.)
    rest = np.zeros_like(old)
    ratio = gate.reference(w, b)/gate.reference(w, a)
    first, second = [gate.run(rest, w, port, 2, impulse=0.1) for port in (a, b)]
    assert first[0, 0]/second[0, 0] == pytest.approx(ratio)
    assert first[0, 0] == pytest.approx(0.025)
    assert second[1, 2] == 0.


def test_ramp_and_external_ledger():
    w, ports = setup()
    n = 64
    demand = gate.ramp(n, 4)
    trace = [gate.run(np.zeros((4, 2)), w, port, len(demand), demand=demand) for port in ports]
    np.testing.assert_allclose(trace[1][:, 0], np.cumsum(demand), rtol=0., atol=1e-14)
    ratio = 1+ports[1][0].alpha*ports[1][1]
    np.testing.assert_allclose(trace[1][:, 2], ratio*trace[0][:, 2], rtol=0., atol=1e-14)
    for path, port in zip(trace, ports, strict=True):
        stats = gate.works(path, n, 4)
        assert stats["lower"] < gate.reference(w, port) < stats["upper"]
        path[-1, 0] = 0.1
        with pytest.raises(ArithmeticError):
            gate.works(path, n, 4)


@pytest.mark.parametrize("n,h", [(12, 4), (7, 2), (23, 9)])
def test_linear_loss_cancels_under_reversal(n, h):
    # Compute the linear force independently on the two histories.
    m = h-1
    v = gate.ramp(n, h)
    q = np.arange(m, 0, -1, dtype=float)
    q /= q.sum()
    force = v-np.convolve(v, np.r_[0., q])[:len(v)]
    work = force*v
    impulse_mass = np.arange(1, h)@q
    assert (work[:n+m].sum()-work[n+m:].sum())*n**2 == pytest.approx(impulse_mass)


def test_precommitted_decision():
    coarse = dict(midpoint=0.998, lower=0.9, upper=1.1)
    fine = dict(midpoint=0.9995, lower=0.95, upper=1.05)
    assert gate.verdict(1., 1., coarse, fine) == "matched"
    assert gate.verdict(1., 0.99, coarse, fine) == "impulse-miss"
    assert gate.verdict(1., 1., coarse, dict(fine, lower=1.01)) == "work-miss"
    assert gate.verdict(1., 1., coarse, dict(fine, upper=1.1)) == "inconclusive"
