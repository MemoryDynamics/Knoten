from fractions import Fraction as Q

import numpy as np
import pytest

from experiments.current.reference.shared_memory_receiver_bound_modes import (
    brackets, inertia, mode_metrics, radial_matrix,
)
from experiments.current.reference.shared_memory_receiver_scattering import ROT, potentials


def test_block_inertia_matches_dense_spectral_count():
    rng = np.random.default_rng(42)
    raw = rng.normal(size=(11, 2, 2))
    onsite = (raw+raw.transpose(0, 2, 1))/2 - .8*np.eye(2)
    matrix = radial_matrix(onsite, .7).toarray()
    np.testing.assert_array_equal(matrix, matrix.T)
    assert 0 < inertia(onsite, .7) == np.count_nonzero(np.linalg.eigvalsh(matrix) < 0) < len(matrix)


def test_count_bisection_finds_distinct_crossings_and_rejects_multiplicity():
    roots = np.array([.37, .82, .93])
    counts, intervals = brackets(lambda x: np.count_nonzero(roots < x), .3, 1.)
    assert counts == [0, 3]
    assert all(lo <= root <= hi for (lo, hi), root in zip(intervals, roots, strict=True))
    with pytest.raises(ValueError, match="multiple"):
        brackets(lambda x: 2*int(x > .7), .3, 1.)


def test_full_mode_reconstruction_against_a_finite_vacuum_sine_mode():
    n, h, omega = 27, .3, .67
    r = h*np.arange(1, n)
    k = 3*np.pi/(n*h)
    k2 = 4*np.sin(k*h/2)**2/h**2
    nu = np.sqrt(np.linalg.eigvalsh([[2.5+k2, -1.], [-1., 1.]])[-1])
    shape = np.sin(k*r)
    template = shape/np.sqrt(h*(shape@shape))
    metric, pair = mode_metrics(r, np.zeros_like(r), omega, nu-omega,
                                np.stack((shape, shape), axis=-1), template)
    np.testing.assert_allclose(pair[:, 1, 0], shape/(1-nu**2), rtol=1e-13, atol=1e-13)
    assert metric["residual"] < 1e-12
    assert metric["twice_rotating_energy"] > 0


def test_exact_broad_gap_lower_polynomial_has_positive_nonconstant_blocks():
    # This analytic check came after the frozen numerical run.
    minus_sq = Q(4, 25)
    plus_resp, minus_resp = 1/(1-Q(3)), 1/(1-minus_sq)
    d, e = (plus_resp+minus_resp)/2, (plus_resp-minus_resp)/2
    b = 1/(1-Q(7, 10)**2)
    lower_plus = Q(5, 2)-3-plus_resp
    lower_minus = Q(5, 2)-minus_sq-minus_resp
    first = (21-6*b-6*d, -4*e, 7-2*b-2*d)
    second = (40-6*b-9*d, -3*e, 8-2*b-d)
    assert lower_plus == 0 and lower_minus == Q(1207, 1050)
    assert first[0] > 0 and first[0]*first[2]-first[1]**2 == Q(2893679, 509796) > 0
    assert second[0] > 0 and second[0]*second[2]-second[1]**2 == Q(353533, 4046) > 0
    assert Q(1733, 1000)**2 > 3 and Q(1733, 1000)-2*Q(69, 100) < Q(2, 5)

    c0 = ROT @ np.diag([0., float(lower_minus)]) @ ROT.T
    c1, c2 = (np.array([[a, off], [off, c]], dtype=float) for a, off, c in (first, second))
    for omega in (.69, .695, .70):
        for sigma in (1.001-omega, .81, 1.731-omega):
            f = np.array([-.8, 0., .1, .44, 1.1])
            lower = c0+f[:, None, None]**2*c1+f[:, None, None]**4*c2
            assembled = ROT @ potentials(f, omega**2, sigma, "memory") @ ROT.T
            assert np.min(np.linalg.eigvalsh(assembled-lower)) >= 0.
