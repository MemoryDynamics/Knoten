"""Prepared native FIFO states, no stochastic paths or fitted parameters."""

import numpy as np

from emergenz_knoten.core import SimulationConfig, finite_memory_step, update_history
from emergenz_knoten.kernels import exponential_memory_weights


def _visible_steps(history, steps, *, attraction=0.0):
    history = history.copy()
    h, dim = history.shape
    config = SimulationConfig(
        dim=dim, alpha=0.5, max_memory=h, eta=1.0, epsilon=0.0,
        amplitude_att=attraction,
    )
    weights = exponential_memory_weights(config.alpha, h, memory_mass=config.memory_mass)
    rng = np.random.default_rng(0)  # The native step still draws when epsilon is zero.
    visible = []
    for _ in range(steps):
        x = finite_memory_step(history[0], history, weights, config, rng=rng)
        visible.append(x[0])
        update_history(history, x, h)
    return np.array(visible)


def test_hidden_distances_can_reverse_the_same_visible_read():
    a = np.sqrt(2 * np.log(2))
    right = np.array([[0., 0.], [-1., a], [1., a]])
    left = np.array([[0., 0.], [-1., np.sqrt(2) * a], [1., 0.]])
    np.testing.assert_array_equal(right[:, 0], left[:, 0])
    actual = [_visible_steps(h, 1)[0] for h in (right, left)]
    expected = np.exp(-0.5) / 16
    np.testing.assert_allclose(actual, [expected, -expected], rtol=0, atol=1e-14)


def test_all_three_hidden_distances_matter_not_just_distances_to_head():
    first = np.array([[0., 0.], [-1., 1.], [1., 1.]])
    second = first.copy()
    second[2, 1] = -1.
    x, y = [_visible_steps(h, 2) for h in (first, second)]
    assert x[0] == y[0]
    assert abs(x[1] - y[1]) > 1e-5


def test_same_hidden_geometry_same_visible_future_through_renewal():
    visible = np.array([0., -1., 1.])
    z = np.array([[0., 0.], [1., 2.], [2., -1.]])
    embedding = np.array([[1., 1., 1., 1.], [1., -1., 1., -1.]]) / 2
    high = z @ embedding + np.array([2., 1., -1., 3.])
    low_path, high_path = [
        _visible_steps(np.column_stack((visible, hidden)), 6, attraction=0.35)
        for hidden in (z, high)
    ]
    np.testing.assert_allclose(low_path, high_path, atol=1e-14, rtol=0)


def test_hidden_motion_does_not_start_a_flat_visible_history():
    history = np.array([[2., 0.], [2., -1.], [2., 3.]])
    np.testing.assert_array_equal(_visible_steps(history, 6), np.full(6, 2.))
