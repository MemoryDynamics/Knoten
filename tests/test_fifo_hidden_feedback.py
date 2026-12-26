"""Non-target controls for distance reconstruction from projected FIFO writes."""

import numpy as np
import pytest

from emergenz_knoten import core
from experiments.current.reference.fifo_hidden_feedback import (
    forecast, native, reconstruct, reduced_write,
)


def test_distance_window_recovers_noncollinear_hidden_gram_at_h_four():
    cfg = core.SimulationConfig(
        dim=5, alpha=0.25, max_memory=4, epsilon=0., eta=1., amplitude_att=0.,
    )
    weights = 0.25*0.75**np.arange(4)
    history = np.array([[0., 0., 0., 0., 0.], [1., 0., 0., 0.3, -0.2],
                        [0., 1., 0., 0.6, 0.1], [0., 0., 1., -0.1, 0.2]])
    writes, final = native(history, cfg, weights, 3)
    full = np.vstack((history[::-1], writes))
    prefix = full[:, :3].copy()
    gram, _ = reconstruct(prefix, weights)
    window = full[-5:-1][::-1]
    z = window[1:, 3:]-window[0, 3:]
    np.testing.assert_allclose(gram, z @ z.T, atol=1e-12, rtol=0.)
    projected, next_gram = reduced_write(window[:, :3], gram, weights)
    np.testing.assert_allclose(projected, final[:, :3], atol=1e-12, rtol=0.)
    z = final[1:, 3:]-final[0, 3:]
    np.testing.assert_allclose(next_gram, z @ z.T, atol=1e-12, rtol=0.)


def test_no_hidden_motion_means_no_difference_against_playback():
    weights = np.array([0.5, 0.25])
    prefix = np.array([[-1.], [0.], [0.25*np.exp(-0.5)]])
    paths, condition = forecast(prefix, weights, np.array([-0.3]), 3)
    assert condition == 1.
    np.testing.assert_allclose(paths[:, 1], paths[:, 2], atol=1e-14, rtol=0.)
    assert np.max(abs(paths[:, 0]-paths[:, 1])) > 0.1


def test_flat_visible_history_does_not_determine_response():
    cfg = core.SimulationConfig(dim=2, alpha=0.5, max_memory=2, epsilon=0., eta=1., amplitude_att=0.)
    weights = np.array([0.5, 0.25])
    responses = []
    for z in (0., 1.):
        state = np.array([[0., 0.], [0., z]])
        passive, final = native(state, cfg, weights, 1)
        prefix = np.vstack((state[::-1], passive))[:, :1]
        np.testing.assert_array_equal(prefix, 0.)
        with pytest.raises(ValueError, match="unidentifiable"):
            reconstruct(prefix, weights)
        final[0, 0] += 0.5
        responses.append(native(final, cfg, weights, 1)[0][0, 0])
    assert responses[0] > responses[1]


def test_impossible_distance_and_unexplained_transverse_step_rejected():
    weights = np.array([0.5, 0.25])
    with pytest.raises(ValueError, match="inconsistent hidden"):
        reconstruct(np.array([[-1.], [0.], [0.4]]), weights)
    with pytest.raises(ValueError, match="outside visible"):
        reconstruct(np.array([[-1., 0.], [0., 0.], [0.1, 0.1]]), weights)
