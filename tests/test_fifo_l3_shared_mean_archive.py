"""Reconstruct the relative propagators directly from saved coordinates."""

from hashlib import file_digest
import json
from pathlib import Path

import numpy as np


def test_shared_mean_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    record = directory / "fifo_l3_shared_mean_2026-12-28.json"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "32736b3b79ad698fd09f393ca0d23c08bcffa17c"
    assert data["outcome"] == "expansion"
    assert [r["seed"] for r in data["rows"]] == [403000, 607000]
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    paths = np.load(source, allow_pickle=False)[1, [0, 4]]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert raw.shape == (2, 2, 2, 2400, 2, 2) and np.isfinite(raw).all()
    h = 0.9448058117057436 * 1e-10
    assert h == data["delta"]
    shifts = h*np.stack((np.eye(2), -np.eye(2)), axis=1)
    reference = paths[:, None, 2400:, None, :] + shifts[:, None]
    assert abs(raw[0]-reference).max()/h == data["control"] <= 0.01
    weights = 0.005*0.995**np.arange(2400)
    for i, row in enumerate(data["rows"]):
        assert row["outcome"] == "expansion"
        product = np.eye(2)
        areas = []
        for n in range(2399, 4799):
            x, y = (paths[i, n]-paths[i, n-2399:n+1][::-1]).T
            sq = x*x+y*y
            rep = weights*np.exp(-sq/2)
            att = weights*(3.5/9)*np.exp(-sq/18)
            iso = 1+0.075*np.sum(rep-att)
            radial = 0.075*(att/9-rep)
            a = iso+radial@(x*x)
            b = radial@(x*y)
            c = iso+radial@(y*y)
            product = np.array([[a, b], [b, c]]) @ product
            areas.append(a*c-b*b)
        assert min(areas) > 1.009
        np.testing.assert_allclose([min(areas), max(areas)], [row["min_det"], row["max_det"]],
                                   rtol=0., atol=1e-14)
        np.testing.assert_allclose(product, row["predicted"], rtol=1e-9)
        np.testing.assert_allclose(np.prod(areas), np.linalg.det(product), rtol=1e-9)
        gains = np.linalg.svd(product, compute_uv=False)
        np.testing.assert_allclose(gains, row["singular"], rtol=1e-9)
        assert min(gains) > 1000
        measured = (raw[1, i, :, -1, 0]-raw[1, i, :, -1, 1]).T/(2*h)
        np.testing.assert_array_equal(measured, row["measured"])
        error = np.linalg.norm(product-measured, 2)/max(gains)
        assert error <= 0.01 and abs(error-row["relative_error"]) < 1e-9
