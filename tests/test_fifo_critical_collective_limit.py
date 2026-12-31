"""Static identities for the critical collective comparison, without evolving a pair."""

from fractions import Fraction as Q
from itertools import product

import numpy as np
import pytest


def test_projected_advances_differ_only_at_the_two_ends():
    w = np.array([3, 5, 0, 7, 1], dtype=float)
    ages = np.arange(len(w))
    m = len(w)-1
    mu = w @ ages
    q = np.cumsum(w[:0:-1])[::-1]/mu
    b = np.cumsum(q[::-1])[::-1]
    assert b.sum() == pytest.approx((w @ (ages**2)+mu)/(2*mu))
    # Arbitrary steps, deliberately not an orbit or a smooth ramp.
    v = np.array([[i % 3-1, i % 5-2] for i in range(-m, 17)], dtype=float)
    for n in (1, 3, 4, 17):
        lag = np.array([v[m+k-1::-1][:m] for k in range(n)])
        projected = (lag.transpose(0, 2, 1) @ b)/b.sum()
        diff = v[m:m+n].sum(axis=0)-projected.sum(axis=0)
        edges = [v[m+n-j:m+n].sum(axis=0)-v[m-j:m].sum(axis=0)
                 for j in range(1, m+1)]
        np.testing.assert_allclose(diff, b @ edges/b.sum(), atol=1e-14)
        assert np.linalg.norm(diff) <= 2*m*np.linalg.norm(v, axis=1).max()


def test_conditional_sampling_and_shared_preparation():
    for k in (1, 2, 5):
        signs = list(product((-1, 1), repeat=k))
        second = sum(Q(sum(seq), k)**2 for seq in signs)/len(signs)
        assert second == Q(1, k)
        shared = [(s,)*k for s in (-1, 1)]
        assert sum(Q(sum(seq), k)**2 for seq in shared)/2 == 1
        assert max(abs(Q(sum(seq), k)-1) for seq in signs if seq.count(-1) == 1) == Q(2, k)


def test_gaussian_ball_lipschitz_and_why_the_ball_matters():
    r = np.linspace(0., 1., 101)
    tangential = np.exp(-r*r/2)-(7/18)*np.exp(-r*r/18)
    radial = (1-r*r)*np.exp(-r*r/2)-(7/18)*(1-r*r/9)*np.exp(-r*r/18)
    assert max(abs(tangential).max(), abs(radial).max()) <= 11/18
    outside = -2*np.exp(-1.5)-(7/18)*(2/3)*np.exp(-1/6)
    assert abs(outside) > 11/18


def test_force_and_kinetic_work_balance_for_heterogeneous_types():
    # Three coordinate velocities, three unequal types; gradients are antisymmetric.
    w = np.array([0.6, 1.2, 0.8])
    delay = np.array([1.5, 2., 3.])
    vel = np.array([[1., 2.], [3., -2.], [-1., 0.]])
    pos = np.array([[0., 1.], [0.2, 0.], [1., 0.5]])
    d = pos[:, None, :]-pos[None, :, :]
    r2 = np.sum(d*d, axis=-1)
    grad = (-np.exp(-r2/2)+(7/18)*np.exp(-r2/18))[:, :, None]*d
    acceleration = -(grad*w[None, :, None]).sum(axis=1)/(2*delay[:, None])
    force = (delay*w)[:, None]*acceleration
    kinetic_rate = (force*vel).sum()
    potential_rate = sum(w[i]*w[j]*(grad[i, j] @ (vel[i]-vel[j]))/2
                         for i in range(3) for j in range(i))
    np.testing.assert_allclose(force.sum(axis=0), 0., atol=1e-14)
    assert kinetic_rate == pytest.approx(-potential_rate)
    wrong = delay[:, None]*acceleration
    assert np.linalg.norm(wrong.sum(axis=0)) > 1e-4
