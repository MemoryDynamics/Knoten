from fractions import Fraction as Q

from experiments.current.reference.shared_memory_receiver_calibration import (
    OMEGA_SQ,
    Z0,
    calibrated_inertia,
    inverse_full,
    inverse_local,
)


def test_static_and_profile_matching_are_exact_but_do_not_fix_the_front():
    inertia = calibrated_inertia()
    assert inertia > 1
    for z in [Q(0), Z0]:
        assert inverse_local(z, Q(2, 3), inertia) == inverse_full(z, Q(2, 3))
    assert inverse_local(Z0, Q(2, 3), Q(1)) != inverse_full(Z0, Q(2, 3))


def test_residual_factor_changes_sign_at_calibration_frequency():
    for z in [Z0/2, (Z0+OMEGA_SQ)/2]:
        expected = -z*(z-Z0) / ((1-Z0)*(1-z))
        assert inverse_full(z, Q(2, 3)) - inverse_local(z, Q(2, 3), calibrated_inertia()) == expected


def test_flux_countercheck_has_propagating_and_evanescent_bands():
    gap_full = Q(1, 2)
    gap_local = inverse_full(Q(0), Q(0)) / calibrated_inertia()
    z = (gap_full + gap_local) / 2
    assert inverse_full(z, Q(0)) < 0 < inverse_local(z, Q(0), calibrated_inertia())
    z = (gap_local + OMEGA_SQ) / 2
    assert inverse_full(z, Q(0)) < inverse_local(z, Q(0), calibrated_inertia()) < 0
