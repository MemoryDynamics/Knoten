import numpy as np
import pytest

from experiments.current.reference.fifo_native_two_turn_clock import (
    block_bound, drift_tube_bound, gaussian_hessian_bound, periodic_skeleton,
)
from experiments.current.reference.fifo_native_write_visibility import local_turns


def test_skeleton_fits_one_common_clock_and_has_two_independent_geometric_signs():
    r = .61
    path, loop, travel, chord = periodic_skeleton(r, .32, -1, 1)
    assert len(path) == 2*(loop+travel)
    np.testing.assert_allclose(path[[0, loop, loop+travel, 2*loop+travel]],
                               [[-r, 0.], [-r, 0.], [r, 0.], [r, 0.]])
    steps = np.diff(np.vstack((path, path[0])), axis=0)
    assert np.max(np.linalg.norm(steps, axis=1)) <= chord+1e-14
    np.testing.assert_array_equal(np.sign(local_turns(path[:loop+1], [-2*r, 0.], 1.01*r, 0.)), -1)
    np.testing.assert_array_equal(np.sign(local_turns(path[loop+travel:2*loop+travel+1], [2*r, 0.],
                                                       1.01*r, 0.)), 1)


def test_hessian_envelope_includes_the_internal_radial_extremum_and_head_cancels():
    width, amp = 1.3, .7
    assert gaussian_hessian_bound(1.6*width, 1.9*width, width, amp) == pytest.approx(
        2*np.exp(-1.5)*amp/width**2)
    radii = np.linspace(.4, 3.2, 1000)
    k = (radii/width)**2
    bound = gaussian_hessian_bound(.4, 3.2, width, amp)
    assert bound >= np.max(np.maximum(1, np.abs(k-1))*np.exp(-k/2))*amp/width**2-1e-15
    assert drift_tube_bound(np.zeros((1, 2)), np.ones(1), .2) == 0.


def test_frozen_block_bound_uses_displacement_not_sum_of_step_errors():
    points = np.array([[0., 0.], [1., 0.], [0., 0.], [2., 0.]])
    get = points.__getitem__
    out = block_bound(get, lambda n: points[n:n+1], 0, 3, .2, .4, np.ones(1))
    assert out["frozen_residual"] == 2.
    assert out["tube_allowance"] == .4
    assert out["necessary_noise_sd"] == pytest.approx(1.6/(.4*np.sqrt(3)))
