"""Check the frozen decision from reported distances, without reading any paths."""

from fractions import Fraction
import json
from math import ceil, floor
from pathlib import Path


def test_pair_alias_decision():
    root = Path(__file__).resolve().parents[1]
    archive = root / "paper/paper_i/evidence/native_empty_formation_gate_2026-12-14"
    info = json.loads((archive / "summary.json").read_text(encoding="utf-8"))
    report = root / "reports/project/meta/preregistration/fifo_pair_readout_alias_2026-12-26.json"
    data = json.loads(report.read_text(encoding="utf-8"))
    assert data["head"] == "68875f09ceb0542e6e5b67b96691d0ec5d5e3366"
    assert (data["pair_start"], data["end"], data["horizon"]) == (9001, 12000, 2400)
    eps = Fraction(info["epsilon"])
    assert 0 < eps < Fraction(7, 10**6)
    scale = data["scale"]
    assert scale == 10**18
    floor_rms = floor(scale * eps / (100 * (1 + 4 * eps**2)))
    assert data["fresh_rms"] == [floor_rms, ceil(scale * eps / 100)]
    r = Fraction(199, 200)
    for arm, extrema in (("prepared", (91267104, 143513968, 527991038)),
                         ("empty", (90873721, 301897987, 529643588))):
        rows = data[arm]
        assert [row["seed"] for row in rows] == [*range(403000, 403004), *range(607000, 607004)]
        for row in rows:
            beta = Fraction(row["beta_upper_pico"], 10**12)
            assert 0 < beta <= Fraction(1, 100)
            cap = 2*r*(1-r)*beta**3 / ((1+r)*((1+r)**2 - r*beta**2))
            lo, hi = row["last_x_diameter"]
            assert 0 < lo <= hi <= row["all_directions_upper"] == ceil(scale * cap)
            assert 100000 * row["all_directions_upper"] < 793 * floor_rms
        assert (min(row["last_x_diameter"][0] for row in rows),
                max(row["last_x_diameter"][1] for row in rows),
                max(row["all_directions_upper"] for row in rows)) == extrema
    assert data["outcome"] == "two-step-alias-below-fresh-scale"
    assert data["finite_tolerance_example_applies"] is True
