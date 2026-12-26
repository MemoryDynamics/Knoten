"""Exhaustive small geometries only; the formation archive is not used here."""

from fractions import Fraction as Q
from itertools import product

import numpy as np
import pytest

from experiments.current.reference.fifo_pair_readout_alias import R, fresh_bounds, pair_bounds


def diameter(angles, horizon):
    """Enumerate both realizations of every pair and compare all final reads."""
    r = float(R)
    z = np.exp(-1j*angles.reshape(-1, 2))
    s = r*z[:, 0]+z[:, 1]
    flipped = (s/s.conjugate())[:, None]*z.conjugate()
    reads = []
    for choice in product((False, True), repeat=len(s)):
        arm = np.where(np.array(choice)[:, None], flipped, z).ravel()
        weights = (1-r)*r**np.arange(horizon)
        for n in range(horizon, len(arm)+1, 2):
            np.testing.assert_allclose(weights @ arm[n-horizon:n][::-1],
                                       weights @ z.ravel()[n-horizon:n][::-1], atol=1e-14, rtol=0.)
        reads.append(weights @ arm[-horizon:][::-1]**2)
    return max(abs(a-b) for a in reads for b in reads)


def test_diameter_certificate_brackets_exhaustive_mirrors_with_expiry():
    positions = np.array([[0., 0.], [0.4, 0.1], [1., -1.], [1.3, -1.2],
                          [2., 3.], [2.4, 3.25], [2.2, 1.], [2.55, 1.2]])
    beta, lo, hi, cap = pair_bounds(positions, 6)
    assert 0 < lo < hi <= cap
    assert lo < diameter(positions[:, 0], 6) < hi
    assert max(np.linalg.norm(positions[1::2]-positions[::2], axis=1)) <= float(beta)
    for direction in ([0., 1.], [0.6, -0.8]):
        assert diameter(positions @ direction, 6) < cap


def test_only_last_fifo_enters_final_diameter():
    positions = np.array([[1., 0.], [1.3, 0.], [0., 1.], [0., 1.]])
    _, lo, hi, cap = pair_bounds(positions, 2)
    assert lo == hi == 0 < cap
    for h in (1, 3, 6):
        with pytest.raises(ValueError):
            pair_bounds(positions, h)


def test_fresh_scale_bounds_and_loss_of_uniqueness_at_finite_tolerance():
    eps = Q(1, 200000)
    r = float(R)
    fundamental, _ = fresh_bounds(eps, 1)
    _, second = fresh_bounds(eps, 2)
    for harmonic in (1, 2):
        lo, hi = fresh_bounds(eps, harmonic)
        rms = float(1-R)*np.sqrt(-np.expm1(-(harmonic*float(eps))**2))
        assert lo < rms < hi
    for theta in (0., 0.003, 0.01):
        length = abs(r*np.exp(1j*theta)+1)
        shortened = length-0.75*float(eps)
        phi = np.arccos((shortened**2-1-r*r)/(2*r))
        assert theta < phi < 0.02
        z = np.exp(1j*np.array([theta, phi]))
        spin = np.exp(-1j*np.angle(r*z+1))
        first = (1-r)*(r*z+1)*spin
        higher = (1-r)*(r*z**2+1)*spin**2
        assert abs(first[0]-first[1]) < fundamental
        assert abs(higher[0]-higher[1]) > second
        assert abs(np.diff(np.angle(z*spin))[0]) > 33*float(eps)
