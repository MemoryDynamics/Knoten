"""Recover a conservative range certificate from the saved endpoint boxes."""

import json
from pathlib import Path


def test_hidden_angle_archive():
    root = Path(__file__).resolve().parents[1]
    directory = root / "reports/project/meta/preregistration"
    data = json.loads((directory / "fifo_hidden_angle_2026-12-27.json").read_text())
    old = json.loads((directory / "fifo_hidden_address_2026-12-27.json").read_text())
    assert data["head"] == "d8d4d8e9436928b6ef6d5b7b803bd1b63ae9d433"
    assert data["outcome"] == "additive-ranges" and data["dps"] == 50
    scale = data["scale"]
    assert scale == 10**15 and data["cosines"] == [-0.5, 0., 0.5]
    assert [p["c"] for p in data["panels"]] == [0, 1]
    for panel, previous in zip(data["panels"], old["panels"], strict=True):
        boxes = []
        mixed = [[0, 0] for _ in range(5)]
        for i, (row, orig) in enumerate(zip(panel["cells"], previous["cells"], strict=True)):
            left, right = sorted(row["ends"])
            # Use only the interval that must be covered, not its uncertain endpoints.
            lo, hi = left[1], right[0]
            assert lo < hi
            boxes.append((lo, hi) if i in (0, 3) else (-hi, -lo))
            if row["monotone_certified"]:
                assert hi-lo > 4*row["curvature"] and row["pad"] == 0
            else:
                assert 2*row["pad"] >= row["curvature"]
            values = [[orig[0]["active"], row["ends"][0]], *row["probes"],
                      [orig[1]["active"], row["ends"][1]]]
            for bounds, (actual, (a, b)) in zip(mixed, values, strict=True):
                assert a-1 <= actual*scale <= b+1
                bounds[0] += a if i in (0, 3) else -b
                bounds[1] += b if i in (0, 3) else -a
        # Can the other three inner boxes cancel either extreme of this outer box?
        for i, (lo, hi) in enumerate(boxes):
            others = boxes[:i]+boxes[i+1:]
            margin = min(-hi-sum(a for a, _ in others), lo+sum(b for _, b in others))
            margin -= panel["cells"][i]["pad"]+1
            assert margin > 10**7 and 0 <= panel["margin_lower"][i]-margin < 10
        assert sum(r["curvature"] for r in panel["cells"]) < 224000000
        assert 292800 <= mixed[2][0] <= mixed[2][1] <= 429600
        assert -6200 <= mixed[0][0]+mixed[-1][0] <= mixed[0][1]+mixed[-1][1] < 0
