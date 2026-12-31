import numpy as np
import pytest

from experiments.current.reference.shared_memory_receiver_profile import (
    NU_TARGET,
    central_z,
    response,
    scales,
    unscale,
)


def test_common_profile_is_fixed_but_its_frequency_sensitivity_is_not():
    z = central_z()
    alpha = 1/(1-z)
    assert 0.488 < z < 0.49 and scales(z)[0] == pytest.approx(NU_TARGET, abs=1e-13)
    np.testing.assert_allclose(scales(z, alpha), scales(z), rtol=0, atol=1e-14)
    assert response(z, alpha)[1] < response(z)[1]


def test_transformed_radial_origin_uses_derivative_not_zero_over_zero():
    s = np.array([0., 0.1, 0.2])
    f = 2+s*s
    got = unscale(s, s*f, 2+3*s*s)
    np.testing.assert_array_equal(got, f)


def test_profile_response_has_required_static_and_profile_limits():
    z = 0.49
    alpha = 1/(1-z)
    assert response(0, alpha)[0] == response(0)[0] == 1
    assert response(z, alpha)[0] == pytest.approx(response(z)[0])
    assert response(z, alpha)[2] == 0 < response(z)[2]
