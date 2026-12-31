"""Static identities for the weighted momentum benchmark, not a population run."""

import math

import numpy as np
from scipy.integrate import quad


def theta(s):
    u = np.clip(s, -0.25, 0.25)
    return 0.5+15/4*(u-32*u**3/3+256*u**5/5)


def test_integrated_pressure_without_log_derivatives():
    def weight(s):
        return 15/4*max(0., 1-16*s*s)**2

    def pressure(s):
        u = np.array([s-2, s+2])
        density = np.exp(-0.5*u**2)/(2*np.sqrt(2*np.pi))
        first = -u @ density
        second = (u**2-1) @ density
        return weight(s)*(first**2/density.sum()-second)/4

    def integral(f):
        return quad(f, -0.25, 0.25, epsabs=1e-13)[0]

    assert abs(integral(weight)-1) < 1e-13
    lower = math.exp(-2)/math.sqrt(2*math.pi)*(4/math.cosh(0.5)**2-1)/4
    assert integral(pressure) < -lower < -0.028963
    width = 16
    radial = quad(lambda r: r/(2*width**2)*math.exp(-r**2/(4*width**2)-r**2/18),
                  0, np.inf, epsabs=1e-13)[0]
    assert abs(radial-9/(9+2*width**2)) < 1e-13
    attraction = (7/8)/(2*(5/4))*7/(6*math.sqrt(math.e))*radial
    assert attraction < 0.004279
    assert lower-attraction > 0.02468


def test_newton_and_mixed_type_kernel_bounds():
    x = np.array([[-0.8, 0., 0.], [0.1, 0.3, 0.], [1.4, -0.6, 0.4], [2., 4., 1.]])
    mass = np.array([35/32, 481/640, 35/32, 481/640])
    p = mass/mass.sum()
    b = np.array([5/4, 13/10]*2)
    w = mass/b
    normal = x[:, 0]
    window = theta(normal)
    ds = normal[:, None]-normal
    d = x[:, None]-x
    sq = np.sum(d*d, axis=-1)
    newton = -ds/(sq+np.eye(len(x)))**1.5
    assert (p*window) @ newton @ p < 0.
    repulsion = ds*np.exp(-sq/2)
    attraction = -ds*7/18*np.exp(-sq/18)
    factor = p*window/b/(len(x)-1)
    assert factor @ repulsion @ w >= 0.
    overlap = p @ np.exp(-np.sum(d[:, :, 1:]**2, axis=-1)/18) @ p
    bound = mass.sum()/(2*b.min()**2*(len(x)-1))*7/(6*math.sqrt(math.e))*overlap
    assert -bound < factor @ attraction @ w < 0.


def test_discrete_impulse_product_and_private_remainder():
    # Prepared states only. Direct finite sums, no calls to a model runner.
    w = np.array([[0.5, 0.25, 0.125], [0.25, 0.1875, 0.140625]]*2)
    ages = np.arange(3)
    mu = w @ ages
    delay = (w @ (ages**2)+mu)/(2*mu)
    shift = 1-1/delay
    total = w.sum(axis=1)
    mass = total*delay
    p = mass/mass.sum()
    kappa = 11/18
    gain = 1/(kappa*mu)
    x = np.array([[-0.14, 0., 0.], [0.02, 0., 0.3], [0.2, 0.2, 0.2], [0.8, 0., -0.3]])
    delta = 1/32
    steps = delta*np.sin(np.arange(24)).reshape(4, 2, 3)
    vmax = np.max(np.linalg.norm(steps, axis=-1))/delta
    old = np.stack((x, x-steps[:, 0], x-steps.sum(axis=1)), axis=1)
    d = x[:, None, None]-old[None]
    sq = (d*d).sum(axis=-1)
    forces = (d*(w*(np.exp(-sq/2)-7/18*np.exp(-sq/18)))[..., None]).sum(axis=2)
    private = forces[np.arange(4), np.arange(4)]
    v = gain[:, None]*private+delta**2*(forces.sum(axis=1)-private)/3
    q = (delay-1)[:, None]
    u0 = (steps[:, 0]+q*steps[:, 1])/(delta*delay[:, None])
    u1 = (v+q*steps[:, 0])/(delta*delay[:, None])
    y0 = x-shift[:, None]*steps[:, 0]
    y1 = x+v-shift[:, None]*v
    np.testing.assert_allclose(y1-y0, delta*u1, atol=1e-15, rtol=0.)
    h0, h1 = theta(y0[:, 0]), theta(y1[:, 0])
    rate = p @ (h1*u1[:, 0]-h0*u0[:, 0])/delta
    accel = (u1-u0)/delta
    assert rate >= (p*h0) @ accel[:, 0]
    diff = y0[:, None]-y0
    dist = np.sum(diff**2, axis=-1)
    coeff = np.exp(-dist/2)-7/18*np.exp(-dist/18)
    leading = (diff*(total*coeff)[..., None]).sum(axis=1)/(3*delay[:, None])
    c1 = (0.5+7/324)*vmax**3*np.max((w @ ages**3)/(kappa*mu*delay))
    c2 = (1+7/18)*vmax/delay.min()*np.max(2*shift.max()*total+mu)
    assert np.max(np.linalg.norm(accel-leading, axis=1)) <= delta*(c1+c2)
