import numpy as np
import pytest

from experiments.current.reference.receiver_radial_linear import solve_dirichlet_robin


@pytest.mark.parametrize("potential", [1.0, -1.0])
def test_manufactured_nonhomogeneous_boundary_has_second_order_convergence(potential):
    errors = []
    for intervals in (64, 128, 256):
        s = np.linspace(0, 3, intervals+1)
        source = np.exp(-s)*(2+(potential-1)*s)
        beta = 0.4
        right = np.exp(-s[-1])*(1+(beta-1)*s[-1])
        got, residual = solve_dirichlet_robin(s, np.full_like(s, potential), source, beta, right)
        errors.append(np.max(np.abs(got-s*np.exp(-s))))
        assert residual < 1e-12
    assert errors[0]/errors[1] > 3.8
    assert errors[1]/errors[2] > 3.8


def test_rejects_nonuniform_grid():
    with pytest.raises(ValueError, match="uniform grid"):
        solve_dirichlet_robin([0, .1, 1], [1, 1, 1], [0, 0, 0], 1, 0)
