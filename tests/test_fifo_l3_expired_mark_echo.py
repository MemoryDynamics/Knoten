from dataclasses import replace

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_expired_mark_echo import (
    CONFIG,
    first_contrast,
    metrics,
    preparation,
    replay,
)


def test_only_last_slot_differs_and_first_impulse_matches_native():
    h = np.column_stack((np.linspace(0, -0.5, 6), np.zeros(6)))
    arms, _ = preparation(h)
    np.testing.assert_array_equal(arms[0, :-1], arms[1, :-1])
    assert np.all(np.abs(arms[:, -1, 0]) == 1)
    config = replace(CONFIG, max_memory=len(h), epsilon=0.005)
    w = core.exponential_memory_weights(config.alpha, len(h), memory_mass=1)
    plus, minus = [replay(arm, w, config, 17, start=4, steps=1)[1] for arm in arms]
    np.testing.assert_allclose(plus-minus, first_contrast(arms, w, config), atol=1e-17)
    for arm, head in zip(arms, (plus, minus), strict=True):
        advanced, _ = core.update_history(arm.copy(), head, len(h))
        np.testing.assert_array_equal(advanced[1:], h[:-1])


def test_rigid_echo_does_not_count_as_shape():
    values = np.array([[0.1, 0.3], [0.9, 0.2], [0.2, 0.6]])
    w = core.exponential_memory_weights(CONFIG.alpha, len(values), memory_mass=1)
    shifted = values @ np.array([[0, 1], [-1, 0]]) + [0.3, 0.5]
    comparison = metrics(values, shifted, w, CONFIG.alpha)
    assert comparison["raw"] > 0.1 and comparison["quotient"] < 1e-15
    shifted[1, 0] += 0.2
    assert metrics(values, shifted, w, CONFIG.alpha)["quotient"] > 0.01
