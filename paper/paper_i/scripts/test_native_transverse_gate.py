import numpy as np
import pytest

from native_transverse_gate import classify, intervals


def known_slope(beta):
    b = 0.5 * np.exp(-1)
    four_positions = np.array([[-1, -1], [-1, 0], [0, 0], [1, -b * beta]])
    return np.tile(four_positions, (2, 128, 1, 1))


@pytest.mark.parametrize("beta, band", [(0, (-0.20, 0.20)), (-1, (-1.35, -0.65))])
def test_slope_and_mirror_invariance(beta, band):
    positions = known_slope(beta)
    measured = intervals(positions)
    mirrored = intervals(positions * [-1, 1])
    np.testing.assert_allclose(measured["estimate"], beta, atol=1e-14)
    np.testing.assert_array_equal(measured["intervals"], mirrored["intervals"])
    assert classify(measured["intervals"], *band) == "pass"


def test_classifier_requires_agreement_for_a_fail():
    assert classify([[0, 0.1], [0.2, 0.3]], -1.35, -0.65) == "fail"
    assert classify([[0, 0.1], [-1.6, -1.4]], -1.35, -0.65) == "inconclusive"
    assert classify([[-1.40, -1.10], [-1.10, -0.90]], -1.35, -0.65) == "inconclusive"


def test_zero_conditioning_velocity_is_not_filtered():
    positions = known_slope(-1)
    positions[0, 0, 2] = positions[0, 0, 1]
    with pytest.raises(ValueError, match="zero conditioning velocity"):
        intervals(positions)
