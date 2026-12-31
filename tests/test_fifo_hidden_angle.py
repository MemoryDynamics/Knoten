"""Non-target range controls; no native angular data."""

from mpmath import iv
import pytest

from experiments.current.reference.fifo_hidden_angle import (
    check_value, curve, enclosure, margins, native, terms,
)


def test_interval_inclusion_needs_all_four_projections():
    assert margins([(0, 1, 0)]*4) == [2]*4
    # One compatible tuple does not suffice for the entire wide marginal.
    assert margins([(0, 4, 0)]+[(0, 1, 0)]*3) == [-1, 5, 5, 5]
    assert margins([(1, 1, 2)]+[(0, 1, 0)]*3) == [-1, 1, 1, 1]


def test_curvature_envelope_for_interior_extremum_and_monotone_control():
    saved = iv.dps
    try:
        iv.dps = 50
        rate = iv.mpf(1)/16
        up = (iv.mpf(1), rate)
        _, _, pad, row = enclosure([up])
        assert row["monotone_certified"] and pad == 0
        bowl = [up, (iv.mpf(1), -rate)]
        center, radius, pad, row = enclosure(bowl)
        assert not row["monotone_certified"] and 0 in radius and radius < 1e-45 and pad > 0
        assert 0 < center-curve(bowl, 0) < pad
        check_value(2., curve(bowl, 0))
        with pytest.raises(ArithmeticError):
            check_value(2.001, curve(bowl, 0))
    finally:
        iv.dps = saved


def test_native_adapter_and_interval_formula_away_from_gate():
    saved = iv.dps
    try:
        iv.dps = 50
        a = iv.sqrt(2*iv.ln(2)/3)
        b = a/3
        for t in (-0.75, 0.125):
            check_value(native(a, b, 2, t), curve(terms(a, b, 2), t))
    finally:
        iv.dps = saved
