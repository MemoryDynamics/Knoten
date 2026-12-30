"""Constructed checks for the finite critical force and work identities."""

from fractions import Fraction as Q

import numpy as np
import pytest


@pytest.mark.parametrize("m,n", [(1, 7), (3, 11), (8, 3)])
def test_ramp_and_release_same_absolute_head(m, n):
    c = 6*n*(Q(n+1, 2)+m)/(n*n-1)
    times = [Q(j, n) for j in range(1, n+1)]
    ramp = [t-c*t*(1-t) for t in times]+[Q(1)]*m
    assert sum(ramp) == 0
    history = [Q(0)]*(m+1)
    for sequence, expected in [(ramp, [-j for j in range(m+1)]),
                               (ramp[::-1]+[Q(0)]*m, [0]*(m+1))]:
        for step in sequence:
            history = [history[0]+step]+history[:-1]
        assert history == expected


@pytest.mark.parametrize("a", [0.25, 0.125])
def test_one_step_impulse_and_exact_work(a):
    w = np.array([0.3, 0.1, 0.05])
    k = 11/18
    age = np.arange(1, 4)
    mu = w@age
    q = np.cumsum(w[::-1])[::-1]/mu
    back = np.cumsum(q[::-1])[::-1]
    memory_time = (w@(age**2+age))/(2*mu)
    mass = memory_time/a
    past = np.array([[0.11, 0.13], [0.3, -0.5], [0.08, 0.31]])
    d = past.cumsum(axis=0)
    sq = np.sum(d*d, axis=1)
    c = np.exp(-sq/2)-7/18*np.exp(-sq/18)
    drift = (w*c)@d/(k*mu)
    correction = (w*(k-c))@d/(k*mu)

    def state(values):
        z = back@values/memory_time
        storage = back@np.sum(values**2, axis=1)/(2*a)
        internal = back@np.sum((values-z)**2, axis=1)/(2*a)
        assert storage == pytest.approx(mass*(z@z)/2+internal)
        return z, storage

    before, initial = state(past)
    for force in [np.zeros(2), np.array([0.4, -0.7])]:
        v = drift+a*force
        after, final = state(np.vstack((v, past[:-1])))
        np.testing.assert_allclose(mass*(after-before), force-correction/a, rtol=0., atol=1e-14)
        loss = (0.5*(q@np.sum((past-v)**2, axis=1))+correction@v)/a
        assert loss >= 0.
        assert force@v-(final-initial) == pytest.approx(loss)
    v = np.array([0.02, 0.01])
    _, uniform = state(np.tile(v, (3, 1)))
    assert uniform == pytest.approx(mass*(v@v)/2)
