"""Check the exact binomial measures and recorded reads without rerunning the ensemble."""

from hashlib import sha256
import json
import math
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
FILE = ROOT/"fifo_source_blocks_2026-12-31.json"
PAIR = ROOT/"fifo_critical_pair_balance_2026-12-30.npy"
W = np.array([[0.5, 0.25, 0.125], [0.25, 0.1875, 0.140625], [0.25, 0.1875, 0.140625]])
ETA = np.array([36/11, 192/55, 192/55])


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "66462dbef9f79d25a8088374b8f49e7cd599f210"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "2143fef99a3af80bcf1f680fdc7e70954e949e4ba4367a2327f6d654c64b57f2"
    )
    assert sha256(PAIR.read_bytes()).hexdigest() == info["source"]
    data = np.load(raw, allow_pickle=False)
    assert data.dtype.names == ("1", "4", "16", "64")
    pair = np.load(PAIR, allow_pickle=False)["256"][:, 2]
    assert abs(data["1"][1][:, [0, 2]]-pair).max() == info["pair_gap"] <= 1e-9
    return info, data


def pushes(old):
    d = old[:, :, None, :1]-old[:, None, :, :]
    r2 = np.sum(d*d, axis=-1)
    w = W*(np.exp(-r2/2)-7/18*np.exp(-r2/18))
    return np.sum(d*w[..., None], axis=-2)


def histories(path):
    speed = np.array([0., 1/2048])
    padded = np.concatenate(([path[0]-2*speed, path[0]-speed], path[:-1]))
    return np.stack((padded[2:], padded[1:-1], padded[:-2]), axis=2)


@pytest.mark.parametrize("size", [1, 4, 16, 64])
def test_synchronous_forces_at_every_write(record, size):
    _, data = record
    traces = data[str(size)]
    assert traces.shape == (size+1, 257, 3, 2)
    for k, path in enumerate(traces):
        count = np.array([1, size-k, k])
        live = count > 0
        assert np.all(path[:, ~live] == 0.)
        old = histories(path)
        center = (old[0]*W[..., None]).sum(axis=1)/W.sum(axis=1)[:, None]
        expected = np.array([[-0.5, 0.], [-1.5, 0.], [0.5, 0.]])
        np.testing.assert_allclose(center[live, 0], expected[live, 0], rtol=0., atol=1e-14)
        assert np.ptp(center[live, 1]) < 1e-14
        force = pushes(old)
        same = force[:, np.arange(3), np.arange(3)]
        other = (force*count[:, None]).sum(axis=2)-same
        expected_step = same*ETA[:, None]+other/(size*256**2)
        np.testing.assert_allclose(np.diff(path, axis=0)[:, live], expected_step[:, live],
                                   rtol=0., atol=1e-14)


def complex_slope(path, size):
    # Differentiate at the archived states, using imaginary perturbations.
    old = histories(path)
    eps = 1e-20
    count = np.array([1, size*(1-1j*eps)/2, size*(1+1j*eps)/2])
    tangent = np.zeros_like(old[0])
    for step in old:
        force = pushes((step+1j*eps*tangent)[None])[0]
        same = force[np.arange(3), np.arange(3)]
        other = (force*count[:, None]).sum(axis=1)-same
        change = (same*ETA[:, None]+other/(size*256**2)).imag/eps
        tangent[:, 1:] = tangent[:, :-1].copy()
        tangent[:, 0] += change
    return 256*(tangent[0, 0, 0]-tangent[0, 1, 0])


def test_slope_and_full_discrete_laws(record):
    info, data = record
    for size, row in zip((4, 16, 64), info["rows"], strict=True):
        assert row["size"] == size
        paths = data[str(size)]
        beta = complex_slope(paths[size//2], size)
        assert beta == pytest.approx(row["slope"], abs=1e-10, rel=0.)
        assert beta < -0.03
        x = paths[:, :, 0, 0]
        first = x[:, 1]-x[:, 0]
        assert first[-1] == row["first"] < -1e-8
        k_est = size*(first/first[-1]+1)/2
        np.testing.assert_allclose(k_est, np.arange(size+1), atol=1e-8, rtol=0.)
        assert abs(x+x[::-1]+1).max() <= row["gap"] <= 1e-9
        assert abs(paths[:, :, 0, 1]-paths[::-1, :, 0, 1]).max() <= row["gap"]
        response = 256*(x[:, -1]-x[:, -2])
        for b, stats in zip((1, 4, 16, 64) if size == 64 else (1, size),
                            row["spreads"], strict=True):
            assert b == stats["blocks"]
            vals = response[::size//b]
            probs = [math.comb(b, r)/2**b for r in range(b+1)]
            rms = math.sqrt(math.fsum(p*v*v for p, v in zip(probs, vals, strict=True)))
            err = math.sqrt(math.fsum(p*(vals[r]-beta*(2*r/b-1))**2
                                      for r, p in enumerate(probs)))
            assert rms == pytest.approx(stats["rms"], rel=1e-13)
            assert err == pytest.approx(stats["linear_rms_error"], rel=0., abs=1e-10)
            assert rms >= 0.003
            if b > 1:
                assert err <= 0.10*rms
    assert row["spreads"][0]["rms"] >= 5*row["spreads"][-1]["rms"]
    assert info["outcome"] == "block-scaling"
