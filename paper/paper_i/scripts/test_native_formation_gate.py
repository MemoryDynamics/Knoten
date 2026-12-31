from dataclasses import replace

import numpy as np
import pytest

from native_formation_gate import CONFIG, RADIUS, THETA, classify, core, measure, trajectory


def test_empty_adapter_matches_canonical_simulator_across_first_fifo_drop():
    config = replace(CONFIG, steps=13, max_memory=4)
    expected = core.simulate_finite_memory(config, seed=51)["samples"]
    np.testing.assert_array_equal(trajectory(config, 51)[1:], expected)


def test_prepared_and_empty_controls_use_identical_noise():
    config = replace(CONFIG, steps=13, max_memory=4, eta=0)
    initial = np.array([[0, 0], [1, 0], [1, -1], [0, -1]])
    np.testing.assert_array_equal(
        trajectory(config, 51, initial_history=initial), trajectory(config, 51)
    )


@pytest.mark.parametrize("sign", [1, -1])
def test_shape_and_rotation_of_both_translated_handednesses(sign):
    def circle(angle):
        return RADIUS * np.column_stack((np.cos(angle), np.sin(angle)))

    target = circle(-THETA * np.arange(2400))
    t = np.arange(3801)
    path = circle(sign * THETA * t + 0.41) + [2, 5]
    measured = measure(path, target, start=2400, stride=200)
    assert measured["accepted_sign"] == sign
    assert measured["signed_rate"] == pytest.approx(sign * THETA)
    assert measure(np.column_stack((t, 0*t)), target, start=2400,
                   stride=200)["accepted_sign"] == 0
    assert measure(np.zeros((len(t), 2)), target, start=2400,
                   stride=200)["accepted_sign"] == 0


def test_gate_outcomes():
    def panels(a, b):
        return [[{"accepted_sign": sign} for sign in panel] for panel in (a, b)]

    assert classify(panels([1, 1, -1, 0], [-1, -1, -1, 0])) == ("pass", [3, 3])
    assert classify(panels([1, 1, -1, 0], [-1, 0, 0, 0])) == ("inconclusive", [3, 1])
    assert classify(panels([0]*4, [0]*4)) == ("fail", [0, 0])
