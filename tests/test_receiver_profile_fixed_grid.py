import numpy as np
import pytest

from experiments.current.reference.shared_memory_receiver_profile_fixed_grid import at_grid_origin


def test_origin_recovers_derivative_of_regular_radial_coordinate():
    errors = []
    for h in (0.01, 0.005):
        s = h*np.arange(5)
        y = 2*s+3*s**3
        errors.append(abs(at_grid_origin(y, h)-2))
    assert errors[0]/errors[1] == pytest.approx(4.)
