"""Static audit of the registered matched-phase experiment, no orbit generation."""

from decimal import Decimal as D, localcontext
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pytest


FILE = (Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
        /"fifo_critical_initial_shift_2026-12-31.json")
W = np.array([[0.5, 0.25, 0.125]]+[[0.25, 0.1875, 0.140625]]*3)


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "e7465f60a595afd2fc8407913426599b35e7c8d9"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "7004281a494913743c89777627910c476532296a81496f50662a362926709e0b"
    )
    paths = np.load(raw, allow_pickle=False)
    assert paths.dtype.names == ("128", "256", "512")
    return info, paths


def initial(n):
    age = W @ np.arange(3)/W.sum(axis=1)
    y = (age-(age[0]+age[1])/2)/(8*n)
    x = np.array([0., 1., 1., 1.])
    start = np.column_stack((x, y))
    one = np.column_stack((x+np.array([0, -3, 0, 3])/(8*n), y-1/(8*n)))
    arms = [np.stack((start, one, np.column_stack((x+np.array(old)/(8*n), y-2/(8*n)))))
            for old in ([0, 0, 7, -7], [0, 7, -7, 0])]
    if n == 512:
        arms.append(arms[0][:, [0, 2, 3, 1]])
    return np.stack(arms)


@pytest.mark.parametrize("n", [128, 256, 512])
def test_phase_matching_and_archived_steps(record, n):
    _, data = record
    paths = data[str(n)]
    init = initial(n)
    assert paths.shape == (len(init), n+1, 4, 2)
    assert np.isfinite(paths).all()
    np.testing.assert_array_equal(np.sort(init[0, :, :, 0]), np.sort(init[1, :, :, 0]))
    phase = (init[:, 0, 1:, 0]-init[:, 1, 1:, 0])*n
    phase += (init[:, 1, 1:, 0]-init[:, 2, 1:, 0])*n*0.3
    np.testing.assert_allclose(phase[0], phase[1, [1, 2, 0]], rtol=0., atol=1e-14)
    for path, state in zip(paths, init, strict=True):
        np.testing.assert_allclose(path[0], state[0], atol=1e-16, rtol=0.)
        sequence = np.concatenate((state[:0:-1], path[:-1]))
        old = np.stack((sequence[2:], sequence[1:-1], sequence[:-2]), axis=2)
        d = path[:-1, :, None, None, :]-old[:, None]
        sq = (d*d).sum(axis=-1)
        coeff = W*(np.exp(-sq/2)-7/18*np.exp(-sq/18))
        forces = (coeff[..., None]*d).sum(axis=3)
        same = forces[:, np.arange(4), np.arange(4)]
        self_gain = np.array([36/11]+[192/55]*3)
        expected = same*self_gain[:, None]+(forces.sum(axis=2)-same)/(3*n**2)
        np.testing.assert_allclose(np.diff(path, axis=0), expected, atol=2e-15, rtol=0.)


def second_from_archive(path):
    # At t=1 only age zero B differs in exact arithmetic.
    with localcontext() as ctx:
        ctx.prec = 60
        n = len(path)-1
        x, y = map(D.from_float, path[1, 0])
        total = D(0)
        for head in path[1, 1:]:
            a, b = map(D.from_float, head)
            d = x-a
            r2 = d*d+(y-b)**2
            total += d*((-r2/2).exp()-D(7)/18*(-r2/18).exp())
        return total/(12*n*n)


def test_read_precision_and_decision(record):
    info, data = record
    pred = np.array(info["prediction"])
    scale = abs(pred).max()
    assert pred.shape == (4,) and scale > 1e-6
    assert info["early"] == pytest.approx(0.0002415915499011591, rel=1e-13)
    for n, row in zip((128, 256, 512), info["rows"], strict=True):
        paths = data[str(n)]
        assert row["n"] == n
        assert np.ptp(paths[:, 1, 0], axis=0).max() == row["first"] <= 1e-16
        dx = (paths[0, :, 0, 0]-paths[1, :, 0, 0])/2
        second = n**5*dx[2]
        assert second == row["second"]
        other = float(second_from_archive(paths[0])-second_from_archive(paths[1]))*n**5/2
        assert abs(other/second-1) < 1e-4
        assert abs(second/info["early"]-1) <= 0.03
        observed = n*dx[n//4::n//4]
        np.testing.assert_array_equal(observed, row["contrast"])
        assert abs(observed-pred).max() == row["error"]
    null = abs(paths[0][:, [0, 2, 3, 1]]-paths[2]).max()
    assert null == row["null"] <= min(1e-9, 0.02*scale/512)
    assert row["error"] <= 0.10*scale
    assert row["error"] <= max(0.001*scale, 0.5*info["rows"][0]["error"])
    assert info["outcome"] == "shift"
