"""Read-only checks on the window report and the subsequent local bounds."""

from fractions import Fraction as Q
import json
from math import factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "reports/project/meta/preregistration/shared_memory_response_window_2026-12-26.json"


def test_window_held_out_intervals_from_integer_readings():
    data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    assert data["head"] == "a6d59ef0c64917de8033ae1a86a9b007b66006a0"
    assert data["one_line_rejection"] == "no certified two-line minor"
    assert [len(row) for row in data["visible_q0_q2_micro"]] == [8, 8]
    forecast = data["forecast_nano"]
    readings = data["held_out_q1_micro"]
    gap = forecast["live"][0]-forecast["replay"][1]
    assert gap > 10**7
    for arm in ("live", "replay"):
        lo, hi = forecast[arm]
        center = (readings[arm]-readings["base"])*1000
        assert data["measured_nano"][arm] == [center-1000, center+1000]
        assert lo < center-1000 < center+1000 < hi
        assert gap > 24*(hi-lo)
    assert data["outcome"] == "separated-visible-forecast"


def test_local_parameter_box_encloses_the_archived_uncertainty():
    bands = json.loads(ARCHIVE.read_text(encoding="utf-8"))["forecast_nano"]
    s0 = [x+y for x, y in zip(bands["q0_slow"], bands["q0_fast"])]
    s2 = [x+y for x, y in zip(bands["q2_slow"], bands["q2_fast"])]
    b0, b1 = bands["memory_sq"]
    g0, g1 = bands["coupling_sq"]
    assert bands["q0_slow"][0] > 490_000_000
    assert 999_000_000 < b0 <= b1 < 1_001_000_000
    assert 997_000_000 < g0 <= g1 < 1_003_000_000
    assert 1_998_000_000 < s2[0]-s0[1] <= s2[1]-s0[0] < 2_002_000_000
    assert 2_499_000_000 < s0[0]-b1 <= s0[1]-b0 < 2_501_000_000


def test_local_laplace_envelopes_with_finite_time_tail():
    def series(x, n):
        return sum(x**j / factorial(j) for j in range(n+1))

    low, high = Q("0.999"), Q("1.001")
    assert Q("1.72")**2 < (Q("3.499")-Q("1.003")/(1+low))/high
    assert Q("1.74")**2 > (Q("3.501")-Q("0.997")/(1+high))/low
    assert Q("1.86")**2 < Q("3.499")/high
    assert Q("1.88")**2 > Q("3.501")/low
    # Odd and even truncations bound exp(-x) from below and above.
    assert series(Q("-3.48"), 23) > Q("0.0307")
    assert series(Q("-3.72"), 24) < Q("0.0243")
    assert 3*series(Q(-1), 8) < Q("1.11")
    tail = Q("0.000009")
    assert series(Q(-12), 60)/Q("0.7") < tail
    live = Q("0.0307")*(1+Q("0.86")**2/10)**2/(48*high)-tail
    replay = Q("0.0243")*Q("1.11")**2/(48*low)+tail
    assert live > Q("0.00072") and replay < Q("0.00064")
