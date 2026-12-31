"""Independent, nonrecursive checks on every recorded pair update."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
FILE = ROOT/"fifo_critical_pair_balance_2026-12-30.json"
M = np.array([35/32, 481/640])


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "4c9ea0759e8ff739482b0406884e5a7ccaf29c8b"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "2c29d0fd4969290ebc2001cf8d1352075a7119a91412c27a2dc7d0737c1ca42f"
    )
    data = np.load(raw, allow_pickle=False)
    assert data.dtype.names == ("256", "1024")
    return info, data


@pytest.mark.parametrize("n", [256, 1024])
def test_pre_update_histories_and_wiring(record, n):
    info, data = record
    raw = data[str(n)]
    assert raw.shape == (n+1, 3, 2, 2)
    assert np.isfinite(raw).all()
    np.testing.assert_array_equal(raw[:, 0, 0], raw[:, 1, 0])
    assert np.all(raw[:, 0, :, 0] == [-0.5, 0.5])
    assert np.all(raw[0] == raw[0, 0])
    assert info["rows"][int(n == 1024)]["null"] == 0.
    # Recover the two pre-initial points without using the runner or the ring.
    pad = np.stack([raw[0]-[0, 2/8/n], raw[0]-[0, 1/8/n]])
    old = np.concatenate((pad, raw[:-1]))
    history = np.stack([old[2:], old[1:-1], old[:-2]], axis=-2)
    weights = np.array([[0.5, 0.25, 0.125], [0.25, 0.1875, 0.140625]])
    centers = (history[0, 0]*weights[:, :, None]).sum(axis=1)/weights.sum(axis=1)[:, None]
    np.testing.assert_allclose(centers[1]-centers[0], [1., 0.], atol=1e-14)

    def push(sources, w):
        d = raw[:-1, ..., None, :]-sources
        sq = (d*d).sum(axis=-1)
        coeff = w*(np.exp(-sq/2)-7/18*np.exp(-sq/18))
        return (d*coeff[..., None]).sum(axis=-2)

    direct = push(history, weights)*np.array([36/11, 192/55])[:, None]
    cross = push(history[:, :, ::-1], weights[::-1])/n**2
    cross[:, 0] = 0.
    cross[:, 1, 0] = 0.
    np.testing.assert_allclose(np.diff(raw, axis=0), direct+cross, atol=1e-14, rtol=0.)


def residual(v, m):
    change = (v*m[:, None]).sum(axis=1)-[0., m.sum()/8]
    scale = np.max(abs(v[:, :, 0]) @ m)
    return np.max(np.linalg.norm(change, axis=1))/scale


def test_recompute_decision(record):
    info, data = record
    for row, n in zip(info["rows"], (256, 1024), strict=True):
        assert row["n"] == n
        raw = data[str(n)]
        pos = raw[:, 2]
        v = n*np.diff(pos, axis=0)
        single = n*np.diff(raw[:, 1], axis=0)
        r = np.linalg.norm(pos[:, 0]-pos[:, 1], axis=1)
        u = 259/512*(np.exp(-r**2/2)-3.5*np.exp(-r**2/18))
        total = (M[:, None]*v**2).sum(axis=(1, 2))/2+u[1:]
        error = max(abs(total-u[0]-M.sum()/128))/max(abs(u-u[0]))
        transfer = [-v[-1, 0, 0], v[-1, 1, 0], single[-1, 1, 0]]
        assert row["transfer"] == pytest.approx(transfer)
        assert min(transfer) >= 0.03
        checks = {"energy": error, "inferred_ratio": transfer[1]/transfer[0],
                  "balanced": residual(v, M), "source": residual(v, np.array([56, 37])),
                  "probe": residual(v, np.array([25, 52])), "one_way": residual(single, M)}
        for key, value in checks.items():
            assert row[key] == pytest.approx(value, rel=1e-10, abs=1e-13)
    coarse, fine = info["rows"]
    assert fine["balanced"] <= 0.005 and fine["energy"] <= 0.02
    assert fine["source"] >= 0.012 and fine["probe"] >= 0.35 and fine["one_way"] >= 0.95
    for name in ("balanced", "energy"):
        assert coarse[name] > 1e-10 and fine[name] <= 0.5*coarse[name]
    assert info["outcome"] == "separated"
