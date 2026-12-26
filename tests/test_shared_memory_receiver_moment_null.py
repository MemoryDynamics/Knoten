from fractions import Fraction as Q

from experiments.current.reference.shared_memory_receiver_moment_null import (
    H,
    differentiate,
    forcing,
    moment,
)


def test_second_derivative_removes_both_temporal_moments():
    second = differentiate(differentiate(H))
    assert moment(second) == 0
    assert moment(second, 1) == 0
    assert forcing(second, 0.5) != 0


def test_zero_area_alone_does_not_remove_first_temporal_moment():
    first = differentiate(H)
    assert moment(first) == 0
    assert moment(first, 1) == -Q(1, 140)


def test_forcing_vanishes_outside_the_pulse_interval():
    for t in (-1, 0, 1, 2):
        assert forcing(differentiate(H), t) == forcing(differentiate(differentiate(H)), t) == 0
