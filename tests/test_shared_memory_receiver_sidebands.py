from fractions import Fraction as Q

from experiments.current.reference.shared_memory_receiver_calibration import inverse_full
from experiments.current.reference.shared_memory_receiver_sidebands import (
    CORE_Z,
    full_channel,
    full_k_sq,
    local_gap_sq,
    opposite_sideband,
    squared_band,
)


def test_factorized_dispersion_matches_full_inverse_response():
    for z in [Q(1, 4), Q(3, 4), Q(2), Q(4)]:
        assert full_k_sq(z) == -inverse_full(z, Q(0))


def test_bounds_treat_signed_frequency_and_do_not_certify_edges():
    assert squared_band((-Q(9, 10), -Q(4, 5))) == (Q(16, 25), Q(81, 100))
    assert squared_band((-Q(1), Q(2))) == (Q(0), Q(4))
    assert full_channel((Q(4, 5), Q(1))) == "uncertified"
    assert full_channel((Q(11, 10), Q(7, 5))) == "closed"


def test_signed_partner_and_control_gap_bounds():
    assert opposite_sideband((Q(2), Q(2))) == (-Q(7, 10), -Q(29, 50))
    assert local_gap_sq(CORE_Z[0]) == Q(6, 11)
    assert local_gap_sq(CORE_Z[1]) == Q(1, 2)
