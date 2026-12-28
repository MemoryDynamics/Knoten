"""Synthetic checks of drop, renewal, passive storage and cycle controls."""

from dataclasses import replace

import numpy as np
import pytest

from experiments.current.reference import fifo_l3_cyclic_work as gate


def test_short_ledger_and_expiry():
    path = np.column_stack((np.arange(8)/4, np.cos(np.arange(8))))
    cfg = replace(gate.CFG, alpha=0.25)
    w = 0.25*0.75**np.arange(4)
    raw = gate.ledger(path, w, cfg)
    values = gate.check_ledger(raw, path, w, cfg)
    assert values["residual"] < 1e-14
    assert values["change"] == pytest.approx(values["write"]-values["drop"])
    raw[0, 2] += 1e-5
    with pytest.raises(ArithmeticError):
        gate.check_ledger(raw, path, w, cfg)


@pytest.mark.parametrize("gain", [0., 0.5, 1.])
def test_velocity_storage_inequality(gain):
    w = 0.25*0.75**np.arange(4)
    kappa = 1-3.5/9
    eta = gain/(kappa*(w@np.arange(4)))
    cfg = replace(gate.CFG, alpha=0.25, eta=eta)
    path = np.column_stack((np.arange(8)/4, np.cos(np.arange(8))))

    def storage(state):
        past = np.diff(state, axis=0)[::-1]
        mass = sum(w[a]*sum((a-j)*(past[j]@past[j]) for j in range(a)) for a in range(1, 4))
        return eta*kappa*mass/(2*cfg.alpha)

    for i in range(4):
        old = path[i:i+4]
        nxt = path[i+4]
        free = gate.core.finite_memory_step(old[-1], old[::-1], w, cfg, rng=gate.Zero)
        force = (nxt-free)/cfg.alpha
        v = nxt-old[-1]
        bound = force@v-(1-gain)*(v@v)/cfg.alpha
        assert storage(path[i+1:i+5])-storage(old) <= bound+1e-14


def test_held_load_and_turnaround():
    w = 0.25*0.75**np.arange(4)
    cfg = replace(gate.CFG, alpha=0.25)
    x, f, work = gate.cycle(w, cfg, 0.5).T
    np.testing.assert_array_equal(x[3:8], 0.5)
    np.testing.assert_array_equal(x[-4:], 0.)
    assert f[4] != 0. and work[4] == 0.
    np.testing.assert_allclose(work[:8], work[8:], rtol=0., atol=1e-14)
    direct = gate.cycle(w, replace(cfg, eta=0.), 0.5)
    assert direct[:, 2].sum() == pytest.approx(0.5)
    with pytest.raises(ValueError):
        gate.cycle(w, replace(cfg, epsilon=1.), 0.5)


def test_verdict():
    row = dict(drop=1.5, margin=0., change=0.)
    assert gate.summarize([row], -0.8, 1.) == "active-port"
    assert gate.summarize([row], -0.75, 1.) == "inconclusive"
    assert gate.summarize([row], 0., 1.) == "sign-conflict"
    assert gate.summarize([dict(row, drop=0.)], -1., 1.) == "archive-conflict"
