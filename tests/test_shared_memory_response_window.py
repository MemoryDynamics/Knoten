"""Constructed non-target spectra and controls; never run the registered audit."""

from fractions import Fraction as Q
from math import cos, sin, sqrt

import numpy as np
import pytest
from scipy.linalg import expm

from experiments.current.reference.shared_memory_response_window import distinguishable, readout
from experiments.current.reference.shared_memory_window_prediction import (
    Band, UNIT, Unresolved, frequency_square, predict, spectrum, twice_cos,
)


def test_interval_products_sqrt_and_outward_rendering():
    assert Band(-3, 1)*Band(-2, 4) == Band(-12, 6)
    roots = Band(Q(1, 3), Q(5, 2)).sqrt()
    assert roots.lo**2 <= Q(1, 3) and roots.hi**2 >= Q(5, 2)
    assert Band(Q(-1, 3), Q(1, 3)).nano() == [-333333334, 333333334]
    assert not distinguishable(Band(Q(1), Q(2)), Band(Q(0), Q(1, 2)))


@pytest.mark.parametrize("z", [Q(1, 20), Q(9, 4), Q(89, 10)])
def test_inverse_frequency_encloses_both_taylor_ends(z):
    estimate = frequency_square(twice_cos(z))
    assert estimate.lo <= z <= estimate.hi
    assert estimate.hi-estimate.lo < Q(1, 10**8)


def test_one_missing_line_or_out_of_band_cannot_supply_a_forecast():
    single = [round(UNIT*sin(1.3*t+0.4)) for t in range(8)]
    with pytest.raises(Unresolved, match="minor"):
        spectrum(single)
    with pytest.raises(Unresolved, match="frequency band"):
        frequency_square(Band(Q(-2), Q(-2)))
    with pytest.raises(ValueError, match="eight"):
        spectrum(single[:-1])


def test_different_apparatus_arbitrary_phases_and_held_out_response():
    def stiffness(q):
        return np.array([[2.+0.75*q, -1.25], [-1.25, 1.5]])

    def trace(q):
        low, high = np.sqrt(np.linalg.eigvalsh(stiffness(q)))
        return [round(UNIT*(cos(low*t+0.3)+0.75*sin(high*t))) for t in range(8)]

    bands = predict(trace(0), trace(2))
    for q in (0, 2):
        for mode, value in zip(("slow", "fast"), np.linalg.eigvalsh(stiffness(q))):
            estimate = bands[f"q{q}_{mode}"]
            assert estimate.lo < value < estimate.hi
    assert bands["memory_sq"].lo < 1.5 < bands["memory_sq"].hi
    assert bands["coupling_sq"].lo < 1.25**2 < bands["coupling_sq"].hi
    zero = np.zeros((2, 2))
    gen = np.block([[zero, np.eye(2)], [-stiffness(1), zero]])
    live = expm(2*gen)[0, 2]
    replay = sin(2*sqrt(2.75))/sqrt(2.75)
    assert bands["live"].lo < live < bands["live"].hi
    assert bands["replay"].lo < replay < bands["replay"].hi
    assert distinguishable(bands["live"], bands["replay"])
    with pytest.raises(Unresolved, match="dispersion"):
        predict(trace(0), trace(0))


def test_independent_rounding_check_and_replay_at_other_wave_number():
    q = Q(1, 2)
    passive = readout(q, 1)
    driven = readout(q, 1, impulse=True)
    replay = readout(q, 1, impulse=True, playback=True)
    assert passive == readout(q, 1, playback=True)
    assert driven > replay
    assert abs((replay-passive)/UNIT-sin(sqrt(3))/sqrt(3)) <= 1/UNIT
