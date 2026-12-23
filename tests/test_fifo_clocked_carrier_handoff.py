from fractions import Fraction as Q
from math import pi

import numpy as np
import pytest

from experiments.current.reference.fifo_clocked_carrier_handoff import conserved, contact, preparation, transport


def test_second_interface_keeps_balance_and_routes_the_actual_expired_slot():
    q = np.array([-.31, .12, -.77, 1.2, 1.6, .9, .9])[:, None]
    p = np.array([.73, -.13, .52, .26, -.43, .14, .43])[:, None]
    clocks = np.array([1.7, 3.2])
    q1, p1, clocks1, gap = contact(q, p, clocks, 1)
    np.testing.assert_allclose(conserved(q1, p1, clocks1), conserved(q, p, clocks), atol=1e-14)
    assert q1[4, 0] == pytest.approx(q[3, 0])
    assert q1[6, 0] == pytest.approx(q[5, 0])
    assert p1[6, 0] == pytest.approx(p[5, 0]+p[6, 0])
    assert p1[3, 0] == pytest.approx(p[3, 0]-p[6, 0])
    assert (.5*clocks[1]**2-.5*clocks1[1]**2) == pytest.approx(gap)


def test_comoving_momentum_pair_refocuses_at_half_period_but_an_unbalanced_kick_does_not():
    q = np.array([-1., .2, -.8, 1.7, 1.4, 2.2, .4])[:, None]
    p = np.array([.3, .2, 1.2, -.1, .7, .6, .9])[:, None]
    kick = .31
    clocks = np.array([1.4, 2.2])
    base_q, base_p = transport(q, p, pi)
    unbalanced = p.copy()
    unbalanced[6, 0] += kick
    missed_q, _ = transport(q, unbalanced, pi)
    assert missed_q[6, 0]-base_q[6, 0] == pytest.approx(pi*kick/2)
    balanced = unbalanced.copy()
    balanced[0, 0] -= kick
    focus_q, focus_p = transport(q, balanced, pi)
    np.testing.assert_allclose(focus_q, base_q, atol=1e-14)
    assert focus_p[6, 0]-base_p[6, 0] == pytest.approx(-kick)
    assert focus_q[3, 0] == pytest.approx(q[3, 0]+pi*p[3, 0])
    np.testing.assert_allclose(conserved(focus_q, focus_p, clocks), conserved(q, balanced, clocks), atol=1e-14)


def test_unique_clock_sync_is_reflected_in_the_prepared_input_without_running_it():
    center, head = Q(1), Q(3, 2)
    tail = head-center
    assert tail == Q(1, 2)
    for incoming in (Q(3, 4), Q(5, 4)):
        gap = (incoming**2+tail**2)/2+incoming*(tail-head)
        assert gap == -Q(11, 32)
    for sign in (-1, 1):
        q, p, clocks, _ = preparation(sign, float(tail))
        assert p[5, 0] == float(tail)
        np.testing.assert_allclose(conserved(q, p, clocks), [165/32, 4.], atol=1e-14)
