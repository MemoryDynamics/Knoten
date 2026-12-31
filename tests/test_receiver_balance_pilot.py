import numpy as np
import pytest

from experiments.current.reference import receiver_balance_pilot as pilot
from experiments.current.reference.receiver_flux_quadrature import METHODS, integrate


def test_manufactured_oracle_distinguishes_through_positive_and_negative():
    for c in pilot.cases(11, 4):
        delta = c.charge - c.charge[..., :1]
        contrast = pilot.even_excess(delta)
        np.testing.assert_allclose(contrast[c.time >= pilot.LATE], c.retained, atol=1e-14)
        assert np.any(np.abs(contrast[c.time < pilot.LATE]) > 0.1)


def test_exact_balance_and_broken_sign_are_distinguished(monkeypatch):
    c = pilot.cases(11, 2)[1]
    integral = c.charge[..., :1] - c.charge
    monkeypatch.setattr(pilot.quadrature, "integrate", lambda *_: integral)
    assert pilot.score(METHODS[0], c)["pass"]
    monkeypatch.setattr(pilot.quadrature, "integrate", lambda *_: -integral)
    assert not pilot.score(METHODS[0], c)["pass"]


@pytest.mark.parametrize("method", METHODS)
def test_constant_flux_on_nonuniform_grid(method):
    times = np.array([0., .1, .32, .61, 1.])
    got = integrate(method, times, np.full((2, 3, 5), 2.))
    np.testing.assert_allclose(got, np.broadcast_to(2*times, got.shape), atol=1e-14)


def test_selection_rejects_smaller_error_if_ineligible():
    results = [{"method": method, "eligible": i > 0, "max_even_error": i,
                "max_raw_error": i} for i, method in enumerate(METHODS)]
    assert pilot.select(results) == METHODS[1]
    with pytest.raises(ValueError, match="candidate sequence"):
        pilot.select(results[::-1])
