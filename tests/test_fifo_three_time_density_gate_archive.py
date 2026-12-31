"""Verify the stored trajectory and decision, without invoking the simulator."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr


FILE = (Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
        /"fifo_three_time_density_gate_2026-12-31.json")


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "abda3765d7662ed6aade2cf2b72a90a0cf963d32"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "e93f69ccbf1521967bdbb03c7b703e39db28c695da4cb0b2131d7e301cad60d1")
    x = np.load(raw, allow_pickle=False)
    assert x.shape == (67, 200, 3) and np.isfinite(x).all()
    return info, x


def test_preparation_by_quadrature(record):
    _, x = record

    def density(s):
        return np.exp(-s*s/2)*(1+s*s)**2/(6*np.sqrt(2*np.pi))

    def mass(s):
        return 0.5+quad(density, 0, s)[0]

    cuts = [-np.inf]+[brentq(lambda s: mass(s)-p, -9., 9.) for p in np.arange(1, 8)/8]+[np.inf]
    means = [8*quad(lambda s: s*density(s), a, b)[0] for a, b in zip(cuts[:-1], cuts[1:], strict=True)]
    assert np.all(x[:3] == x[0]) and len(np.unique(x[0], axis=0)) == 200
    np.testing.assert_allclose(np.unique(x[0, :, 0]), means, rtol=0., atol=1e-11)
    for axis in (1, 2):
        np.testing.assert_allclose(ndtr(np.unique(x[0, :, axis])/16),
                                   [0.1, 0.3, 0.5, 0.7, 0.9], rtol=0., atol=1e-13)
    assert abs(x+x[:, ::-1]).max() < 1e-9


def test_all_12800_writes_by_age(record):
    _, x = record
    index = np.arange(200)
    for n in range(2, 66):
        update = np.zeros_like(x[n])
        for lag, w in enumerate((0.5, 0.25, 0.125)):
            d = x[n, :, None]-x[n-lag]
            r2 = np.einsum("ijk,ijk->ij", d, d)
            c = np.exp(-r2/2)-7/18*np.exp(-r2/18)
            own = c[index, index, None]*d[index, index]
            np.fill_diagonal(c, 0.)
            cross = np.einsum("ij,ijk->ik", c, d)
            update += w*(36/11*own+cross/(199*128**2))
        np.testing.assert_allclose(x[n+1]-x[n], update, rtol=0., atol=1e-13)


def test_decision_from_positions(record):
    info, x = record
    r = info["result"]
    y = (4*x[2:]+x[1:-1])/5
    readings = []
    for n, sign in ((0, 1), (32, -1), (64, 1)):
        s = abs(x[n:n+3, :, 0])/2
        h = abs(y[n, :, 0])/2
        readings.append([h.mean(), ((s[0]+2*s[1]+4*s[2])/7).mean(),
                         sign*(s*sign).min(axis=0).mean(), abs(s-h).max(axis=0).mean()])
    names = ("corrected", "geometric", "favorable", "error")
    moments = dict(zip(names, np.array(readings).T, strict=True))
    moments["reference"] = np.array([0.8643749408697708, 0.8628545789134672, 0.8587247235589107])
    for key, d in moments.items():
        np.testing.assert_allclose(d, r["moments"][key], atol=1e-13, rtol=0.)
    rates = {k: 16*np.diff(d, n=2)[0] for k, d in moments.items() if k != "error"}
    assert r["rates"] == pytest.approx(rates, rel=0., abs=1e-12)

    speed = np.sqrt(np.sum((x[3:]-x[2:-1])**2, axis=2)).max(axis=1)*128
    v = speed.max()
    slope = (speed*128/np.arange(1, 65)).max()
    overlap = max((np.exp(-(z[:, None, 1]-z[:, 1])**2/18)
                   * np.exp(-(z[:, None, 2]-z[:, 2])**2/18)).mean() for z in y[1:-1])
    a = 0.7*200/199*7/12*np.exp(-0.5)*overlap
    rest = ((0.5+7/324)*36/11*v**3+(25/18)*0.85*v*0.8)/128
    loss = 16*np.dot(moments["error"], [1, 2, 1])
    floor = -a-rest-loss
    scalars = dict(speed=v, speed_over_time=slope, overlap=overlap, attraction=a, rest=rest,
                   loss=loss, floor=floor)
    assert {k: r[k] for k in scalars} == pytest.approx(scalars, abs=1e-12, rel=0.)
    assert slope < 0.060 and rates["corrected"] >= -a-rest
    assert rates["geometric"] >= rates["favorable"] >= floor > -0.018772 > rates["reference"]/2
    assert info["outcome"] == "separated"
