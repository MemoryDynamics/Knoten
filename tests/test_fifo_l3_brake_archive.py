"""Verify the stored brake trajectories and certify their terminal cones."""

from hashlib import file_digest
import json
from pathlib import Path

import numpy as np


def exact_cone(window, lower=True):
    # Compare the dyadic positions by integer arithmetic, without normalizing the chord.
    pairs = [value.as_integer_ratio() for value in window.ravel().tolist()]
    scale = max(q for _, q in pairs)
    flat = [n*(scale//q) for n, q in pairs]
    xs, ys = flat[::2], flat[1::2]
    cx, cy = xs[-1]-xs[0], ys[-1]-ys[0]
    chord2 = cx*cx+cy*cy
    h = len(window)
    for i in range(1, h):
        dx, dy = xs[i]-xs[i-1], ys[i]-ys[i-1]
        dot = dx*cx+dy*cy
        if dot <= 10*abs(dy*cx-dx*cy):
            return False
        if lower and (10*h*dot)**2 <= 9*scale**2*chord2:
            return False
        if (25*h)**2*(dx*dx+dy*dy) >= (17*scale)**2:
            return False
    return True


def check_brake(prefix, path, gain, gamma):
    h = 2400
    age = np.arange(h)
    w = 0.005*0.995**age
    coupled = 0.075*(11/18)*(199-2599*0.995**h)
    np.testing.assert_allclose(1+0.005*gamma, coupled/gain, rtol=1e-13)
    # Reconstruct the unscaled force on both sides of each buffer exchange.
    full = np.vstack((prefix, path))
    for j in range(0, len(path), h):
        for k in (j, j+h//2, j+h-1):
            history = full[k:k+h][::-1]
            d = history[0]-history
            sq = np.sum(d*d, axis=1)
            force = (w*(np.exp(-sq/2)-(7/18)*np.exp(-sq/18))) @ d
            velocity = path[k]-history[0]
            np.testing.assert_allclose(velocity+0.005*gamma*velocity, 0.075*force,
                                       rtol=0., atol=2e-13)
    speeds = np.hypot(*np.diff(full[h-1:], axis=0).T).reshape(-1, h)
    return speeds.max(axis=1), gamma*np.sum(speeds**2, axis=1)


def test_brake_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    record = directory / "fifo_l3_brake_2026-12-28.json"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "b933755b9af473e10683e47ba1f65fb47cfd577a"
    assert data["outcome"] == "directed"
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    past = np.load(source, allow_pickle=False)[1, :, -2400:]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert [r["seed"] for r in data["rows"]] == [403000, 403001, 403002, 403003,
                                                607000, 607001, 607002, 607003]
    for name, gain, blocks in [("control", 0.5, 2), ("near", 1.01, 10)]:
        assert raw[name].shape == (8, blocks*2400, 2) and np.isfinite(raw[name]).all()
        load = data["loads"][name]
        assert load["gain"] == gain and load["windows"] == blocks
        for old, path, row in zip(past, raw[name], data["rows"], strict=True):
            peaks, work = check_brake(old, path, gain, load["gamma"])
            np.testing.assert_allclose(peaks, row[name]["peaks"], rtol=1e-12)
            np.testing.assert_allclose(work, row[name]["work"], rtol=1e-12)
            if name == "control":
                initial = np.hypot(*np.diff(old, axis=0).T).max()
                assert np.all(peaks <= initial*np.array([0.5, 0.25])+1e-13)
            else:
                assert row["cone"]["entered"] and exact_cone(path[-2400:])
                assert work[-1] > 0.
