"""Reconstruct impulse, work and selected native force balances from the archive."""

import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
FILE = ROOT/"fifo_critical_impulse_work_2026-12-30.json"
BASELINE = ROOT/"fifo_l3_critical_brake_2026-12-30.npy"
H = 2400
AGES = np.arange(H)
W = 0.005*0.995**AGES
GAIN = 0.075*(11/18)*math.fsum(W*AGES)


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "d08523c2dc2433a275d28b0ad308a1cb340efec0"
    assert info["raw_sha256"] == hashlib.sha256(raw.read_bytes()).hexdigest() == (
        "f444e58a5788cba342f0d2a5010f2583389d18260d066ab0c491fa214240418d"
    )
    assert info["source"] == hashlib.sha256(BASELINE.read_bytes()).hexdigest() == (
        "aa6fa4a358505c7123eddaabc0d455044ce21f2fbbc33d4203ffd5dba3d54d76"
    )
    data = np.load(raw, allow_pickle=False)
    assert data.dtype.names == ("free", "impulse", "19200", "38400")
    assert sum(data[key].shape[1]*2 for key in data.dtype.names) == 273588
    return info, data


def test_free_null_and_probes(record):
    info, data = record
    free = data["free"]
    assert np.all(free[:, :, 2] == 0.)
    assert abs(free[1]-free[0]).max() == info["free_gap"] <= 1e-10
    assert np.linalg.norm(free[0, -1]-free[0, 0]) > 0.
    assert np.all(data["impulse"][:, 0, 2] == 0.02)
    assert np.all(data["impulse"][:, 1:, 2] == 0.)
    assert np.all(data["impulse"][:, :, 1] == 0.)


@pytest.mark.parametrize("port", [0, 1])
def test_checkpoints_against_direct_gaussians(record, port):
    info, data = record
    eta = 0.075 if port else 0.075/GAIN
    brake = GAIN-1 if port else 0.
    assert info["rows"][port]["eta"] == pytest.approx(eta, rel=1e-13)
    assert info["rows"][port]["gamma"] == pytest.approx(brake/0.005, rel=1e-13)
    for key in data.dtype.names:
        block = data[key][port]
        assert np.isfinite(block).all()
        before = (np.load(BASELINE, mmap_mode="r", allow_pickle=False)[0, -H:]
                  if key == "free" else np.zeros((H, 2)))
        path = np.vstack((before, block[:, :2]))
        points = {0, 1, H-1, len(block)-1}
        if key.isdigit():
            n = int(key)
            points.update([n//2, n-1, n+H-2, n+H-1, n*2+H-2, len(block)-H])
        for t in points:
            old = path[t:t+H][::-1]
            d = old[0]-old
            s = (d*d).sum(axis=1)/2
            drift = eta*((W*(np.exp(-s)-(7/18)*np.exp(-s/9))) @ d)
            probe = np.array([block[t, 2]*0.005, 0.])
            np.testing.assert_allclose((block[t, :2]-old[0])*(1+brake),
                                       drift+probe, atol=2e-13, rtol=0.)


@pytest.mark.parametrize("port", [0, 1])
def test_reconstruct_signed_works(record, port):
    info, data = record
    row = info["rows"][port]
    x = data["impulse"][port, :, 0]
    mi = 0.02*H/(x[-1]-x[H-1])
    delay = math.fsum(W*AGES*(AGES+1)/2)/math.fsum(W*AGES)
    mass = delay*(GAIN if port else 1.)/0.005
    assert mass == pytest.approx(row["expected"], rel=1e-13)
    assert mi == pytest.approx(row["impulse"], rel=1e-13)
    errors = []
    for n, res in zip((19200, 38400), row["ramps"], strict=True):
        x, y, f = data[str(n)][port].T
        split = n+H-1
        assert n == res["n"]
        assert abs(y).max() < 1e-14
        assert abs(x[split-H:split]+AGES[::-1]/n).max() < 1e-11
        assert abs(x[-H:]).max() < 1e-11
        v = np.diff(x, prepend=0.)
        j = np.arange(1, n+1)
        prescribed = j/n**2*(1-3*(n+2*H-1)*(n-j)/(n**2-1))
        np.testing.assert_allclose(v[:n], prescribed, rtol=0., atol=1e-13)
        np.testing.assert_allclose(v[n:split], 1/n, rtol=0., atol=1e-13)
        np.testing.assert_allclose(v[split:2*split], v[:split][::-1], rtol=0., atol=2e-13)
        assert abs(v[2*split:]).max() < 1e-13
        power = f*v
        load = math.fsum(power[:split])
        release = math.fsum(power[split:])
        lower, upper = -2*n*n*release, 2*n*n*load
        mid = (lower+upper)/2
        for key, value in (("loading", load), ("release", release), ("lower", lower),
                           ("upper", upper), ("midpoint", mid)):
            assert res[key] == pytest.approx(value, rel=1e-12, abs=1e-18)
        errors.append(abs(mid/mi-1))
        assert lower <= mi <= upper
        if n == 38400:
            assert max(1-lower/mi, upper/mi-1) <= 0.09
    assert abs(mi/mass-1) <= 1e-4
    assert errors[1] <= 0.001 and errors[0] > 1e-8
    assert 0.10 <= errors[1]/errors[0] <= 0.50
    assert info["outcome"] == row["verdict"] == "matched"
