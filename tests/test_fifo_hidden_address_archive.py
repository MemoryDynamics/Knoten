"""Check all label assignments from the two archived binary response panels."""

from fractions import Fraction as Q
import json
from pathlib import Path


def test_hidden_address_archive():
    root = Path(__file__).resolve().parents[1]
    archive = root / "reports/project/meta/preregistration/fifo_hidden_address_2026-12-27.json"
    data = json.loads(archive.read_text(encoding="utf-8"))
    assert data["head"] == "70aa2df7e2d5c0d665eda6749428476f9aa75884"
    assert data["outcome"] == "nonadditive-support" and data["tolerance"] == 1e-10
    assert [p["c"] for p in data["panels"]] == [0, 1]
    for panel in data["panels"]:
        cells = panel["cells"]
        assert len(cells) == 4 and all([x["sign"] for x in cell] == [-1, 1] for cell in cells)
        assert len({r["x"] for cell in cells for r in cell}) == 1
        for cell in cells:
            for r in cell:
                for key, value in zip(("x", "z", "active", "replay"), r["decimal"], strict=True):
                    assert abs(Q(r[key])-Q(value)) < Q(167, 10**20)

        def diff(mask, key):
            a, b, c, d = (Q(cell[(mask >> i) & 1][key]) for i, cell in enumerate(cells))
            return (d-b)-(c-a)

        replay = [diff(mask, "replay") for mask in (0, 15)]
        assert list(map(float, replay)) == panel["playback"]
        assert max(map(abs, replay)) < 4.34e-19
        differences = [diff(mask, "active") for mask in range(16)]
        assert differences[0] < 0 < differences[-1]
        assert abs(differences[0]+differences[-1])/2 < 1e-10
        assert float(min(map(abs, differences))) == panel["gap"] > 79*4e-10
        split = min(abs(Q(a["active"])-Q(b["active"])) for a, b in cells)
        assert float(split) == panel["split"] > 2e-10
        assert panel["separated"] is True
