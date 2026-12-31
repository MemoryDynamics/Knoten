"""Independent checks for the three-position-moment comparison; no model run."""

from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import ndtri


def wave(t, s):
    a = 1+0.5j*t
    return (1+1j*t/a+s*s/a**2)*np.exp(-s*s/(4*a))/np.sqrt(a*6*sqrt(2*pi))


def test_wave_equation_and_moments():
    s = np.linspace(-5., 5., 51)
    moments = []
    for t in (0., 0.25, 0.5, 2.75):
        dt, dx = 1e-5, 2e-4
        lhs = 1j*(wave(t+dt, s)-wave(t-dt, s))/(2*dt)
        rhs = -(wave(t, s+dx)-2*wave(t, s)+wave(t, s-dx))/(2*dx**2)
        np.testing.assert_allclose(lhs, rhs, rtol=0., atol=2e-8)
        norm = quad(lambda x: 2*abs(wave(t, x))**2, 0, np.inf)[0]
        d = quad(lambda x: x*abs(wave(t, x))**2, 0, np.inf)[0]
        assert abs(norm-1) < 1e-11
        assert abs(d-(13+5*t*t/4)/(6*sqrt(2*pi*(1+t*t/4)))) < 1e-11
        moments.append(d)
    assert abs(np.diff(moments[:3], n=2)[0]*16+0.04175189437) < 1e-11


def test_tent_weights_and_support_at_zero_and_crossings():
    for k in (1, 3, 32):
        s = np.sin(np.arange(2*k+1)*2.1)
        s[k] = 0.
        h = abs(s)/2
        w = (k-abs(np.arange(1, 2*k)-k))/k**2
        assert abs(w.sum()-1.) < 1e-14
        assert abs(w@np.diff(h, n=2)-(h[0]-2*h[k]+h[-1])/k**2) < 1e-14
        assert np.all(np.diff(h, n=2) >= np.sign(s[1:-1])*np.diff(s, n=2)/2-1e-14)


def test_replication_bound_from_transverse_grid_only():
    z = 16*ndtri((np.arange(5)+0.5)/5)
    gamma = np.mean(np.exp(-(z[:, None]-z)**2/18))**2
    assert gamma < 0.041311
    w, t, delta = 7/8, 0.5, 1/128
    g = 13/6*exp(-0.5)
    assert g < 1.315 and w*t*(t+delta)*g/2 < 0.146
    assert min(np.diff(z)) > 8.38
    for distance, cutoff, bound in ((8.38, 8.08, 0.084), (8.38*sqrt(2), 11.55, 0.0028)):
        assert distance-2*0.146 > cutoff
        assert cutoff*(exp(-cutoff**2/2)+7/18*exp(-cutoff**2/18)) < bound
    v = 0.03
    assert w*t*(1.315+4*0.084+20*0.0028)/25 < v
    gamma_max = 0.041311+v*(t+delta)*exp(-0.5)/3
    assert w/1.25*200/199*7/12*exp(-0.5)*gamma_max < 0.011050
    c = ((0.5+7/324)*1.25*v**3/((11/18)*0.5)+(1+7/18)*v*(0.4*w+0.5))/1.25
    assert delta*c < 0.000222
    assert 0.011050+0.000222+2*delta*v/(t/2)**2 <= 0.018772
