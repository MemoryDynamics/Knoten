"""Method checks at other geometries and times; no local target run."""

from fractions import Fraction as Q

from mpmath import iv, libmp
import numpy as np
import pytest
from scipy.integrate import quad
from scipy.linalg import expm

from experiments.current.reference.shared_memory_local_transfer import (
    PICO, classify, enclose, exact, radial_weight, responses, tail_limit,
)


@pytest.fixture(autouse=True)
def high_precision():
    previous = iv.dps
    iv.dps = 50
    yield
    iv.dps = previous


def test_finite_modes_against_direct_time_integral_and_first_order_flow():
    rate = 3
    duration = Q(5, 4)
    modes = responses(exact(4), exact(2), exact(Q(1, 2)), exact(3), rate, exact(duration))
    for arm, stiffness in {
        "live": np.array([[4., -0.5], [-0.5, 2.]]),
        "replay": np.diag([4., 2.]),
        "pivot": np.diag([3., 2.]),
    }.items():
        zero = np.zeros_like(stiffness)
        generator = np.block([[zero, np.eye(2)], [-stiffness, zero]])
        reference, _ = quad(lambda t: np.exp(-rate*t)*expm(t*generator)[0, 2],
                            0., float(duration), epsabs=1e-14)
        assert abs(float(modes[arm].mid)-reference) < 1e-13


def test_normalization_by_geometric_overlap_of_offset_unit_balls():
    # At t=0 the derivative of the visible signal is the normalized overlap.
    # Distance = radius = 1 gives two spherical caps of height 1/2.
    h = exact(Q(1, 2))
    total = sum(h*radial_weight(j*h, exact(1), 1) for j in range(1, 181))
    assert abs(float(total.mid)-5/16) < 4/90**2


def test_high_frequency_and_interval_to_integer_round_outwards():
    bound = tail_limit(300, Q(1, 4))
    assert bound == Q(4, 75**4)
    for n, h in ((1, Q(1, 4)), (100, Q(1, 2))):
        with pytest.raises(ValueError):
            tail_limit(n, h)
    sample = exact(Q(-2, 7))
    lo, hi = enclose(sample, bound)["enclosed"]
    assert Q(lo, PICO) <= Q(-2, 7)-bound < Q(-2, 7)+bound <= Q(hi, PICO)
    with pytest.raises(ArithmeticError):
        enclose(iv.mpf([0, 1]), bound)


def test_thresholds_use_the_certified_edge_not_the_midpoint():
    def row(lo, hi):
        return {"enclosed": [lo, hi]}

    windows = {
        "prefront": {key: row(-1, 1) for key in ("live", "replay", "pivot")},
        "rate_1": {"live": row(800_000_000, 810_000_000), "replay": row(0, 600_000_000),
                   "pivot": row(740_000_000, 750_000_000)},
        "rate_2": {"live": row(1, 2), "pivot": row(1_000_002, 2_000_000)},
    }
    assert classify(windows) == ("spatial-feedback-separated", "unresolved")
    windows["rate_2"]["pivot"]["enclosed"][0] += 1
    assert classify(windows)[1] == "constant-term-excluded"
    windows["rate_1"]["live"]["enclosed"][0] = 720_000_000
    assert classify(windows)[0] == "local-forecast-not-confirmed"
    windows["prefront"]["pivot"] = row(-2, -1)
    assert classify(windows)[0] == "prefront-control-failed"


def test_finite_time_price_of_class_exclusion():
    # Uniform tail bound for every mass-squared below/above 17/8, not a scan.
    pivot_mass = iv.sqrt(exact(Q(17, 8)))
    price1 = 2*iv.exp(-12)/pivot_mass
    price2 = iv.exp(-24)*(exact(Q(25, 4))+1/(2*pivot_mass))
    assert Q(*libmp.to_rational(price1._mpi_[1])) < Q(1, 10**5)
    assert Q(*libmp.to_rational(price2._mpi_[1])) < Q(1, 10**6)
