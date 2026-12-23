import numpy as np
from scipy.linalg import expm

from experiments.current.reference.shared_memory_receiver_core_write import (
    evolve, operators, radial_second, terminal_template,
)


def test_radial_stencil_uses_odd_dirichlet_image():
    n, h = 17, .19
    k = np.pi*3/(n*h)
    q = np.sin(k*h*np.arange(1, n))
    symbol = (-2*np.cos(2*k*h)+32*np.cos(k*h)-30)/(12*h*h)
    np.testing.assert_allclose(radial_second(q, h), symbol*q, atol=1e-12)


def test_operator_matches_second_derivative_of_original_rotating_potential():
    f, omega = .43, .69
    p = f*(1+f*f)/(1-omega**2)
    apply = operators(np.full(9, f), omega, .3)
    direction = np.array([.31+.46j, -.33+.74j])

    def force(u, m):
        return np.array([(2.5+7*abs(u)**2+8*abs(u)**4-omega**2)*u
                         -(1+abs(u)**2)*m-2*u*(u.conjugate()*m).real,
                         (1-omega**2)*m-(1+abs(u)**2)*u])

    h = 1e-5
    finite = (force(*([f, p]+h*direction))-force(*([f, p]-h*direction)))/(2*h)
    np.testing.assert_allclose(apply(np.broadcast_to(direction[:, None], (2, 9)))[:, 4], finite, atol=1e-9)


def test_reversible_split_converges_to_independent_gyroscopic_evolution():
    omega = .67
    a = np.array([[1.7, -.2], [-.2, .8]])
    b = np.array([[1.4, -.4], [-.4, .75]])

    def force(q):
        return a@q.real+1j*(b@q.imag)

    q, v = np.array([.1+.2j, -.4+.3j]), np.array([.41-.76j, .09+.37j])
    zero, eye = np.zeros((2, 2)), np.eye(2)
    matrix = np.block([[zero, zero, eye, zero], [zero, zero, zero, eye],
                       [-a, zero, zero, 2*omega*eye], [zero, -b, -2*omega*eye, zero]])
    expected = expm(.4*matrix)@np.r_[q.real, q.imag, v.real, v.imag]
    errors = []
    for dt in (.02, .01):
        s, w = evolve(force, omega, q, v, dt, round(.4/dt))
        errors.append(np.linalg.norm(np.r_[s.real, s.imag, w.real, w.imag]-expected))
        undo = evolve(force, omega, s, w, -dt, round(.4/dt))
        np.testing.assert_allclose(undo, [q, v], atol=1e-14)
    assert 3.9 < errors[0]/errors[1] < 4.1


def test_terminal_template_is_compact_and_charge_orthogonal():
    h = .2
    r = np.arange(h, 82., h)
    p = r*np.exp(-r/14)
    t = terminal_template(r, p, h)
    assert abs(p@t) < 1e-12
    np.testing.assert_array_equal(t[(r <= 12) | (r >= 48)], 0.)
    np.testing.assert_allclose(h*(t@t), 1.)
