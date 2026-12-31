"""Reconstruct the mixed differences exactly from the eight archived corners."""

from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


def test_three_input_record():
    root = Path(__file__).resolve().parents[1]
    archive = root / "reports/project/meta/preregistration/fifo_three_input_readout_2026-12-27.json"
    data = json.loads(archive.read_text(encoding="utf-8"))
    assert data["head"] == "2f84c317d9f7408655f045308cca207349dc933c"
    corners = {tuple(r["bits"]): list(map(Q, r["native"]+r["reference"])) for r in data["rows"]}
    assert len(data["rows"]) == 8 and list(corners) == list(product((0, 1), repeat=3))

    def pair(c, j):
        return corners[1, 1, c][j]-corners[1, 0, c][j]-corners[0, 1, c][j]+corners[0, 0, c][j]

    assert max(abs(row[j]-row[j+2]) for row in corners.values() for j in (0, 1)) < Q(246, 10**22)
    assert float(pair(0, 0)) == data["first_pair"] < -1e-8
    d1, d2, ref1, ref2, frozen = (pair(1, j)-pair(0, j) for j in range(5))
    assert [float(d1), float(d2)] == data["native_deltas"]
    assert list(map(Q, data["reference_deltas"])) == [ref1, ref2, frozen]
    assert abs(d1) < 1e-15 and abs(ref1) < 1e-50 and frozen == 0
    assert abs(d2-ref2) < 1e-15 and d2 < -1e-10
    assert 0.00133 < d2 / pair(0, 0) < 0.00134
    assert data["outcome"] == "negative-third-difference"
