"""Validate the archived decision and phase identities, without reopening paths."""

import json
from math import exp, expm1, isclose, sin
from pathlib import Path


def test_two_write_archive():
    root = Path(__file__).resolve().parents[1]
    directory = root / "reports/project/meta/preregistration"
    data = json.loads((directory / "fifo_two_write_overlap_2026-12-27.json").read_text())
    alias = json.loads((directory / "fifo_pair_readout_alias_2026-12-26.json").read_text())
    assert data["archive_sha256"] == alias["archive_sha256"]
    assert data["head"] == "2f151d8f7eb601df8aba749a6c83baaa21486668"
    assert data["gap"] == 200 and data["epsilon"] == 6.680785963615917e-06
    expected = {"prepared": (0.87701, 1.13281, 1.17573, 0.93179, 1.77179, 0.21134),
                "empty": (0.87946, 1.13279, 1.17390, 0.93182, 1.77179, 0.21952)}
    for arm, extrema in expected.items():
        rows = data[arm]
        assert [r["seed"] for r in rows] == [*range(403000, 403004), *range(607000, 607004)]
        for row in rows:
            assert row["turn"] in range(9000, 9400, 2)
            branches = row["branches"]
            assert [b["sign"] for b in branches] == [-1, 1]
            weight = sum(min(1., exp(b["log_ratio"])) for b in branches) / 2
            assert isclose(row["overlap"], weight) and weight >= 0.1
            for b in branches:
                assert 0.76 < b["low"] <= 0.95 and b["high"] >= 1.05
                assert b["control_low"] >= 1.05 and b["control_high"] <= 1.
                assert 0 < b["norm"] < 2.029
            # Averaging opposite signs cancels the phase cross term between
            # the two relative-sign controls up to O(epsilon^2) and rounding.
            for j, key in enumerate(("low", "high"), 1):
                t = data["epsilon"] * j
                target = 8*((0.995**200*sin(0.375*t))**2 + sin(0.5*t)**2) / -expm1(-t*t)
                total = sum(b[key]**2 + b["control_" + key]**2 for b in branches)/2
                assert isclose(total, target, rel_tol=1e-8)
            assert row["hit"] is True
        values = [b for r in rows for b in r["branches"]]
        measured = (max(b["low"] for b in values), min(b["high"] for b in values),
                    min(b["control_low"] for b in values), max(b["control_high"] for b in values),
                    max(b["norm"] for b in values), min(r["overlap"] for r in rows))
        assert tuple(round(value, 5) for value in measured) == extrema
    assert data["outcome"] == "finite-tolerance-mimic"
