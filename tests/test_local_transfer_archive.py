"""Read-only checks on the preregistered finite-time transfer, no new sums."""

from fractions import Fraction as Q
import json
from math import ceil, floor
from pathlib import Path


REPORT = (Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
          / "shared_memory_local_transfer_2026-12-26.json")


def test_prefront_and_quadrature_budget():
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    assert data["head"] == "862c587bf55f74c71207ec3f8ee164234a9db97c"
    assert data["interval_backend"] == "mpmath.iv 1.3.0" and data["dps"] == 50
    assert data["nodes"] == 384 and data["step"] == "1/3"
    assert data["scale"] == 10**12
    tail = Q(data["tail"])
    assert tail == Q(4, 128**4)
    units = tail*data["scale"]
    assert set(data["windows"]) == {"prefront", "rate_1", "rate_2"}
    for label, rows in data["windows"].items():
        assert set(rows) == {"live", "replay", "pivot"}
        for row in rows.values():
            a, b = row["partial"]
            lo, hi = row["enclosed"]
            assert 0 <= b-a <= 2
            assert floor(units) <= a-lo <= ceil(units)
            assert floor(units) <= hi-b <= ceil(units)
            if label == "prefront":
                assert lo <= 0 <= hi


def test_claims_from_outer_endpoints():
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    one = data["windows"]["rate_1"]
    two = data["windows"]["rate_2"]
    assert one["live"]["enclosed"][0] > 720_000_000
    assert one["replay"]["enclosed"][1] < 640_000_000
    assert one["live"]["enclosed"][0]-one["pivot"]["enclosed"][1] > 10_000_000
    assert two["pivot"]["enclosed"][0]-two["live"]["enclosed"][1] > 1_000_000
    assert data["outcome"] == "spatial-feedback-separated"
    assert data["secondary"] == "constant-term-excluded"
