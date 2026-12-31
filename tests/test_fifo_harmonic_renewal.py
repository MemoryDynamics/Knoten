"""Kinematic checks on specified writes, not samples of a trajectory law."""

import numpy as np

from emergenz_knoten.core import update_history
from emergenz_knoten.kernels import exponential_memory_weights


def _read(history, weights, k):
    return weights @ np.exp(-1j*k*history[:, 0])


def test_full_turnover_bound_with_the_expired_pair_accounted_for():
    r = 0.7
    h = 4
    weights = exponential_memory_weights(1-r, h, memory_mass=1.)
    theta = np.array([0.3, -0.5, 0.6, -0.1])
    # Force exact cancellation at time zero with a nonzero old phase budget.
    theta[0] = np.arcsin(-weights[1:] @ np.sin(theta[1:])/weights[0])
    states = [theta[:, None].copy(), -theta[:, None].copy()]
    cost = 2*weights @ abs(np.sin(theta))
    for step in range(2*h+1):
        assert abs(_read(states[0], weights, 1)-_read(states[1], weights, 1)) < 1e-14
        if step % h == 0:
            gap = abs(_read(states[0], weights, 2)-_read(states[1], weights, 2))
            assert 0 < gap <= 2*r**step*cost
        for state in states:
            update_history(state, np.arcsin(r**h*np.sin(state[-1])), h)


def test_coarse_endpoints_can_hide_a_fresh_harmonic():
    weights = exponential_memory_weights(0.5, 2, memory_mass=1.)
    a = np.zeros((2, 1))
    b = a.copy()
    for angle in (np.pi/2, -np.pi/6):
        update_history(a, np.array([-angle]), 2)
        update_history(b, np.array([angle]), 2)
    assert abs(_read(a, weights, 1)-_read(b, weights, 1)) < 1e-14
    np.testing.assert_allclose(_read(a, weights, 2)-_read(b, weights, 2),
                               -1j*np.sqrt(3)/2, atol=1e-14, rtol=0.)


def test_reflected_pairs_through_expiry_and_cubic_limit():
    r, h, beta = 0.8, 4, 0.25
    weights = exponential_memory_weights(1-r, h, memory_mass=1.)
    a = np.zeros((h, 1))
    b = a.copy()
    cap = 2*r*(1-r)*(1-r**h)*beta**3/((1+r)*(1+r*r+2*r*np.cos(beta)))
    for offset, angle in [(0.8, 0.1), (0.4, -0.25), (1.2, 0.2), (-0.8, 0.05)]:
        z = np.exp(1j*np.array([offset+angle, offset]))
        s = r*z[0]+z[1]
        mirror = s/s.conjugate()*z.conjugate()
        observed = abs(np.array([r, 1.]) @ (z**2-mirror**2))
        predicted = 4*r*(1-r)*abs(np.sin(angle))*(1-np.cos(angle))/abs(s)**2
        np.testing.assert_allclose(observed, predicted, atol=1e-14, rtol=0.)
        for u, v in zip(z, mirror):
            update_history(a, np.array([-np.angle(u)]), h)
            update_history(b, np.array([-np.angle(v)]), h)
        assert abs(_read(a, weights, 1)-_read(b, weights, 1)) < 1e-14
        assert 0 < abs(_read(a, weights, 2)-_read(b, weights, 2)) <= cap
