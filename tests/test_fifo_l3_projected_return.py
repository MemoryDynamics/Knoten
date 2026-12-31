"""Non-target tests of the projected two-step response."""

from dataclasses import replace

import numpy as np
import pytest

from emergenz_knoten import core
from emergenz_knoten.kernels import double_gaussian_hessian
from experiments.current.reference.fifo_l3_projected_return import (
    branch, mixed_slope, recover_head,
)


@pytest.mark.parametrize("sense", [-1, 1])
def test_two_increments_determine_circle_up_to_reflection(sense):
    theta, lag = 0.23, 7
    t = np.arange(-lag-1, 1)
    z = 1.7*np.exp(1j*(0.78+sense*theta*t))
    v = np.diff(z.real+3.)
    inferred = recover_head(v[-1], v[0], theta, lag)
    assert inferred == pytest.approx(complex(z[-1].real, sense*z[-1].imag), abs=1e-13)
    with pytest.raises(ValueError):
        recover_head(v[-1], v[0], theta, 1)


def test_circle_mixed_derivative_against_kernel_hessian():
    cfg = core.SimulationConfig(dim=2, eta=0.15, alpha=0.3, max_memory=7, memory_mass=2.)
    z = (0.32-0.8j)*np.exp(-1j*0.41*np.arange(7))
    history = np.column_stack((z.real, z.imag))
    w = core.exponential_memory_weights(cfg.alpha, len(z), memory_mass=2.)
    hess = double_gaussian_hessian(history[0], history, w, sigma_rep=1., sigma_att=3.)
    assert mixed_slope(z[0], 0.41, cfg) == pytest.approx(-cfg.eta*hess[0, 1], abs=1e-14)


def test_return_product_on_arbitrary_history_and_collinear_null():
    cfg = core.SimulationConfig(dim=2, eta=0.3, alpha=0.4, max_memory=3, epsilon=0.)
    w = core.exponential_memory_weights(cfg.alpha, 3)
    original = np.array([[0.3, -0.5], [0.2, 0.4], [1., 0.6]])
    for history in (original, original*[1., 0.]):
        first = core.finite_memory_step(history[0], history, w, cfg, rng=np.random.default_rng(42))
        following = np.vstack((first, history[:-1]))
        slopes = [-cfg.eta*double_gaussian_hessian(h[0], h, w, sigma_rep=1., sigma_att=3.)[0, 1]
                  for h in (history, following)]
        gaps = []
        for h in (-1e-4, 1e-4):
            live = branch(history, w, cfg, h)
            replay = branch(history, w, cfg, h, first[1])
            assert live[0] == replay[0]
            gaps.append(live[1]-replay[1])
        assert (gaps[1]-gaps[0])/2e-4 == pytest.approx(np.prod(slopes), abs=1e-10)
        if not history[:, 1].any():
            assert gaps == [0., 0.]
    with pytest.raises(ValueError):
        mixed_slope(1j, 1., replace(cfg, dim=3))
