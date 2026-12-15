import numpy as np
import pytest
from numpy.polynomial import Polynomial

from experiments.current.reference.shared_memory_receiver_pulse_budget import shell_ledger


def test_shell_ledger_charge_tangent_and_finite_boundary():
    r = np.linspace(0, 2, 4001)
    radius, omega, b, b_z = 1.3, .7, 1.5, .2
    # A polynomial family makes differentiated charge and the boundary term exact.
    x = Polynomial([0., 1.])
    f = 1 - x*x/4
    tangent = .2 + x*x/20

    def charge(w):
        delta = w*w-omega*omega
        u = f + delta*tangent
        source = u + u**3
        integral = (x*x*(u*u + (b + delta*b_z)*source**2)).integ()
        return 4*np.pi*w*(integral(radius)-integral(0))

    results = shell_ledger(r, f(r), tangent(r), omega**2, b, b_z, radius)
    q_prime = charge(omega + 1e-5j).imag/1e-5
    assert results["q"] == pytest.approx(charge(omega), rel=1e-12)
    assert results["q_prime"] == pytest.approx(q_prime, rel=1e-8)
    expected = 4*np.pi*radius**2*f.deriv()(radius)*2*omega*tangent(radius)
    assert results["dE_minus_omega_dQ"] == pytest.approx(expected, rel=1e-12)
    assert expected < 0
