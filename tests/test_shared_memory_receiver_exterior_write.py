import numpy as np

from experiments.current.reference.shared_memory_receiver_exterior_write import advance, energy_norm, spectrum


def test_two_branch_recipe_matches_original_equations_at_unregistered_modes_and_time():
    k = np.array([.56, .91, 1.37, 1.75])
    state = spectrum(k, 61, 0.)
    np.testing.assert_array_equal(state[[0, 2, 3]], 0.)
    assert np.min(state[1, :3]) > 0.
    time = .63
    evolved = advance(k, state, time)
    np.testing.assert_allclose(evolved, spectrum(k, 61, time), atol=1e-15, rtol=2e-13)
    np.testing.assert_allclose(energy_norm(k, evolved, .31), energy_norm(k, state, .31), rtol=1e-13)


def test_hidden_memory_curvature_distinguishes_two_visible_equal_states():
    k = np.array([.8, 1.2])
    state = spectrum(k, 77, 0.)
    h = 1e-3
    np.testing.assert_allclose(2*advance(k, state, h)[0]/h**2, state[1], rtol=1e-6)
    np.testing.assert_allclose(advance(k, -state, .21), -advance(k, state, .21), atol=1e-15)
