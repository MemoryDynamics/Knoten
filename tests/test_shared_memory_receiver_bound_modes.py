import numpy as np
import pytest

from experiments.current.reference.shared_memory_receiver_bound_modes import (
    brackets, inertia, mode_metrics, radial_matrix,
)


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
