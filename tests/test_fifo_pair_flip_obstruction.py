from fractions import Fraction

import numpy as np
import pytest

from experiments.current.reference.fifo_pair_flip_obstruction import (
    parity_resonance,
    scalar_companion,
    transverse_derivative_at_minus_one,
)


def geometric(q, h):
    return [(1-q)*q**j for j in range(h)]


def test_short_horizons_lack_a_strict_stable_flip():
    q = Fraction(2, 5)
    with pytest.raises(ValueError, match="age classes"):
        parity_resonance(geometric(q, 2))
    weights = geometric(q, 3)
    assert transverse_derivative_at_minus_one(weights) == 0
    a, _, b_perp = parity_resonance(weights)
    p = np.poly(scalar_companion(weights, a, b_perp))
    np.testing.assert_allclose(p, np.poly([1, -1, -1]), atol=1e-12)


@pytest.mark.parametrize("h", [4, 5, 6, 8, 10, 11])
def test_geometric_parity_certificate_at_fixed_rational_weights(h):
    weights = geometric(Fraction(3, 5), h)
    a, b, b_perp = parity_resonance(weights)
    assert b * sum(weights[1::2]) < 0 < b_perp * sum(weights[1::2])
    assert transverse_derivative_at_minus_one(weights) < 0
    mat = scalar_companion(weights, a, b)
    vals = np.linalg.eigvals(mat)
    assert min(abs(vals - 1j)) < 1e-12
    mat = scalar_companion(weights, a, b_perp)
    vals = np.linalg.eigvals(mat)
    assert any(z.real < -1 and abs(z.imag) < 1e-12 for z in vals)
