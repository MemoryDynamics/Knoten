from fractions import Fraction as Q
from math import pi

import numpy as np
import pytest

from experiments.current.reference.fifo_clocked_carrier_return import analytic_copy_slope, proposed_b_copy


def test_next_copy_is_read_at_rotor_crossing_and_does_not_change_registers():
    q = np.array([3., 0., 0., 1., 1.7, .8, 3.])[:, None]
    p = np.array([.6, -.2, .2, -.3, 0., 0., .6])[:, None]
    q0, p0 = q.copy(), p.copy()
    state = proposed_b_copy(q, p, np.array([1.5, 2.]), 1.1)
    expected_dt = pi*np.sqrt(27)/8
    assert state["b_time"] == pytest.approx(1.1+expected_dt)
    assert state["b_copy_error"] == pytest.approx(3+.6*expected_dt-.8)
    assert state["max_flight_ledger_error"] < 1e-14
    np.testing.assert_array_equal(q, q0)
    np.testing.assert_array_equal(p, p0)


def test_timing_term_is_present_in_the_analytic_copy_slope():
    for sign, exact in ((1, Q(77, 54)), (-1, Q(23, 18))):
        assert analytic_copy_slope(sign)/pi == pytest.approx(float(exact), abs=1e-15)
