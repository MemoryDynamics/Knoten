"""Recompute the signed decision from archived binary increments, not from a rerun."""

from fractions import Fraction as Q
import json
from pathlib import Path


def test_matched_drive_archive():
    root = Path(__file__).resolve().parents[1]
    archive = root / "reports/project/meta/preregistration/fifo_matched_drive_2026-12-27.json"
    data = json.loads(archive.read_text(encoding="utf-8"))
    assert data["head"] == "d0b06d92725a267a667a04045816bc6295b7121c"
    cycle = [1., 0.5, -0.5, -1., -0.5, 0.5, 1.]
    assert len(data["phases"]) == 6 and data["outcome"] == "signed-residual"
    thirds = []
    for i, row in enumerate([data["control"], *data["phases"]]):
        assert row["drive"] == (cycle[i-1:i+1] if i else [0., 0.])
        assert [p["c"] for p in row["pairs"]] == [0, 1]
        pairs = []
        for p in row["pairs"]:
            assert all(abs(Q(x)-Q(p["x"])) < Q(1, 10**15) for x, _ in p["raw"])
            a, b, c, d = (Q(step)**2 for _, step in p["raw"])
            contrast = (d-c)-(b-a)
            assert abs(contrast-Q(p["product"])) < Q(847, 10**21)
            assert abs(contrast-Q(p["pair"])) < Q(1, 10**17)
            pairs.append(contrast)
        third = pairs[1]-pairs[0]
        assert abs(third-Q(row["third"])) < Q(1, 10**17)
        if i:
            assert third * cycle[i-1] > 0
        thirds.append(third)
    means = [(thirds[i]+thirds[i+3])/2 for i in range(1, 4)]
    mean = sum(thirds[1:])/6
    for a, b in zip(means, data["opposite_means"], strict=True):
        assert abs(a-Q(b)) < Q(1, 10**17)
    assert abs(mean-Q(data["average"])) < Q(1, 10**17)
    assert all(-1.1e-9 < value < -1.8e-10 for value in [thirds[0], *means, mean])
