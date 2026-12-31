import numpy as np
import pytest

from experiments.current.reference.shared_memory_receiver_calibration import inverse_full, inverse_local
from experiments.current.reference.shared_memory_receiver_scattering import potentials, solve_radial
from experiments.current.reference.shared_memory_receiver_scattering_readout import boundary_flux


@pytest.mark.parametrize("model", ["memory", "instant"])
def test_vacuum_channels_match_independent_inverse_response(model):
    z, sigma = 0.486, 1.53
    lab_sq = (np.sqrt(z)+sigma)**2, (np.sqrt(z)-sigma)**2
    expected = [inverse_full(n, 0) if model == "memory" else
                inverse_local(n, 0, 1+1/(1-z)) for n in lab_sq]
    np.testing.assert_allclose(potentials(np.array(0.), z, sigma, model), np.diag(expected), atol=1e-13)


def test_profile_hessians_agree_only_in_static_rotating_block():
    f = np.array([0., .3, .55])
    z = .485
    np.testing.assert_allclose(potentials(f, z, 0., "memory"), potentials(f, z, 0., "instant"), atol=1e-13)
    assert not np.allclose(potentials(f, z, .1, "memory"), potentials(f, z, .1, "instant"))


@pytest.mark.parametrize("partner", [-.8, 1.25])
def test_vacuum_regular_reflection_preserves_flux(partner):
    n = 1200
    matrix = np.broadcast_to(np.diag([-1., partner]), (n+1, 2, 2))
    result, state = solve_radial(16., matrix, n, (2.3, -1.))
    np.testing.assert_allclose(result["outgoing_flux_fractions"], [1., 0.], atol=1e-10)
    np.testing.assert_array_equal(state[:, 1], 0.)


def test_local_mixing_produces_converted_but_conserved_flux():
    n = 1200
    r = np.linspace(0, 16, n+1)
    matrix = np.broadcast_to(np.diag([-1., -.8]), (n+1, 2, 2)).copy()
    matrix[:, 0, 1] = matrix[:, 1, 0] = .8*np.exp(-r*r/4)
    report, _ = solve_radial(16., matrix, n, (2.3, -1.))
    assert report["outgoing_flux_fractions"][1] > 1e-4
    assert report["flux_defect"] < 1e-8


def test_independent_readout_recovers_known_open_waves_and_detects_wrong_direction():
    h, k, nu = .03, np.array([1.3, .7]), 2.4
    a = np.sqrt(2/(nu*k[0])) * np.exp(.37j)
    b = a*np.sqrt([.7, .3*k[0]/k[1]]) * np.exp([-.62j, .19j])
    incident = np.array([a, 0.])
    phase = np.exp(1j*h*k)
    end = incident + b
    correct = boundary_flux([incident / phase + b * phase, end], h, k**2, nu)
    np.testing.assert_allclose(correct["fractions"], [.7, .3], atol=1e-13)
    assert correct["energy"] == pytest.approx(1., abs=1e-13)
    assert correct["partner_incoming_ratio"] < 1e-13

    wrong = boundary_flux([incident / phase + b * [phase[0], 1/phase[1]], end], h, k**2, nu)
    assert wrong["partner_incoming_ratio"] > .5


def test_independent_readout_distinguishes_decaying_and_growing_closed_partner():
    h, k, decay, nu = .12, 1.2, .8, 2.6
    a = np.sqrt(2/(nu*k))
    b = -a * np.exp(.81j)
    prev, end = a*np.exp(-1j*h*k)+b*np.exp(1j*h*k), a+b
    closed = .13 + .07j
    valid = boundary_flux([[prev, closed*np.exp(h*decay)], [end, closed]], h, [k**2, -decay**2], nu)
    np.testing.assert_allclose(valid["fractions"], [1., 0.], atol=1e-13)
    assert valid["closed_defect"] < 1e-13

    wrong = boundary_flux([[prev, closed*np.exp(-h*decay)], [end, closed]], h, [k**2, -decay**2], nu)
    assert wrong["closed_defect"] > .01
