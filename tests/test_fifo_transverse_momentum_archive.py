"""Reconstruct the archived 3D momentum comparison from positions only."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pytest
from scipy.special import ndtr


FILE = (Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
        /"fifo_transverse_momentum_2026-12-31.json")
P = 1850


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "d9b19ae76642de9e824ff63e24723e08879e5d24"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "3655aa0f68286b3c185b1172d111580967d9345f3c25d733cf1632edee4893ce"
    )
    paths = np.load(raw, allow_pickle=False)
    assert paths.shape == (2, P, 4, 3) and np.isfinite(paths).all()
    return info, paths


def step(x):
    t = np.clip(2*x+0.5, 0., 1.)
    return t**3*(10+t*(-15+6*t))


def test_grid_and_two_preparations(record):
    _, paths = record
    grid = paths[0, :, 0]
    points, counts = np.unique(grid, axis=0, return_counts=True)
    assert len(points) == 925 and np.all(counts == 2)
    s = np.unique(grid[:, 0])
    np.testing.assert_allclose((ndtr(s-2)+ndtr(s+2))/2, (np.arange(37)+0.5)/37,
                               rtol=0., atol=1e-12)
    for axis in (1, 2):
        z = np.unique(grid[:, axis])
        np.testing.assert_allclose(ndtr(z/16), (np.arange(5)+0.5)/5, rtol=0., atol=1e-13)
    for path, speed in zip(paths, (0., 1/8), strict=True):
        velocities = np.zeros_like(grid)
        velocities[:, 0] = np.tile([speed, -speed], P//2)
        for age in range(3):
            target = grid+(1/5-age)*velocities/256
            np.testing.assert_allclose(path[:, age], target, rtol=0., atol=1e-14)


def test_all_3700_writes(record):
    _, paths = record
    # Contract over source labels before summing ages, explicitly remove self.
    for path in paths:
        for i, reader in enumerate(path[:, 0]):
            d = reader-path[:, :3]
            sq = np.einsum("ijk,ijk->ij", d, d)
            values = np.exp(-sq/2)-7/18*np.exp(-sq/18)
            own = values[i, :, None]*d[i]
            values[i] = 0.
            other = np.einsum("ij,ijk->jk", values, d)
            delta = [0.5, 0.25, 0.125] @ ((36/11)*own+other/((P-1)*256**2))
            assert abs(reader+delta-path[i, 3]).max() < 1e-13


def test_impulse_and_decision(record):
    info, paths = record
    pred = info["prediction"]
    grid = paths[0, :, 0]
    ds = grid[:, None, 0]-grid[:, 0]
    transverse = sum((grid[:, None, i]-grid[:, i])**2 for i in (1, 2))
    r2 = ds*ds+transverse
    diff = step(grid[:, None, 0])-step(grid[:, 0])
    scale = 0.35*P/(P-1)
    cold = scale*np.mean(ds*diff*(np.exp(-r2/2)-7/18*np.exp(-r2/18)))
    overlap = np.exp(-transverse/18).mean()
    attraction = scale*7/6*np.exp(-0.5)*overlap
    q = np.exp(-2)/np.sqrt(2*np.pi)*(4/np.cosh(0.5)**2-1)/4
    kinetic = (1/8)**2*15/(4*37)
    assert pred == pytest.approx(dict(cold=cold, overlap=overlap, attraction=attraction,
                                      quantum_floor=q, kinetic=kinetic), abs=1e-13, rel=0.)
    for row, path, v in zip(info["rows"], paths, [0., 1/8], strict=True):
        x, a, b, nxt = path[:, :, 0].T
        u0 = (4*(x-a)+(a-b))*256/5
        u1 = (4*(nxt-x)+(x-a))*256/5
        h0 = step((4*x+a)/5)
        h1 = step((4*nxt+x)/5)
        rate = 256*np.mean(h1*u1-h0*u0)
        transport = 256*np.mean((h1-h0)*u1)
        force = rate-transport
        rest = ((0.5+7/324)*36/11*v**3+(25/18)*0.85*v*0.8)/256
        assert row == pytest.approx(dict(speed=v, rate=rate, transport=transport,
                                         force=force, allowance=rest), rel=0., abs=1e-12)
        assert transport >= -1e-10 and abs(force-cold) <= rest+1e-8
        assert rate >= -attraction-rest-1e-8
    assert attraction+rest <= q/2
    assert kinetic > 1e-6 and abs(transport/kinetic-1.) <= 0.05
    assert rate-info["rows"][0]["rate"] >= 0.5*kinetic
    assert info["outcome"] == "separated"
