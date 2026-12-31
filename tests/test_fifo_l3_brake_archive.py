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


def test_critical_brake_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    record = directory / "fifo_l3_critical_brake_2026-12-30.json"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "615e294dd39c0c4ae48adf143ff7c74644f0182c"
    assert data["outcome"] == "critical-tail"
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    past = np.load(source, allow_pickle=False)[1, :, -2400:]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert raw.shape == (8, 24000, 2) and np.isfinite(raw).all()
    age = np.arange(2400)
    weights = 0.005*0.995**age
    moment = weights @ age
    gamma = (0.075*moment*(11/18)-1)/0.005
    # Compute mean delay directly from the increment coefficients.
    p = np.cumsum(weights[:0:-1])[::-1]/moment
    delay = p @ age[1:]
    rate = (1-3.5/81)*np.sum(weights*age**3)/(2*(11/18)*moment*delay)
    np.testing.assert_allclose([gamma, rate], [data["gamma"], data["rate"]], rtol=1e-13)
    info = json.loads(source.with_suffix(".json").read_bytes())["silent"]
    for old, path, row, origin in zip(past, raw, data["rows"], info, strict=True):
        assert row["seed"] == origin["seed"] and row["critical_cone"] and row["forecast_ok"]
        assert exact_cone(path[-2400:], lower=False)
        _, work = check_brake(old, path, 1., gamma)
        np.testing.assert_allclose(work, row["work"], rtol=1e-12)
        peaks = path[[11999, 23999]]-path[[11998, 23998]]
        a, b = np.hypot(*peaks.T)**2
        slope = (a-b)/(24000*rate*a*b)
        predicted = gamma*np.log(1+24000*rate*a)/(2*rate)
        error = work[5:].sum()/predicted-1
        x, y = path[[11999, 23999]]-path[[9599, 21599]]
        cosine = x@y/(np.linalg.norm(x)*np.linalg.norm(y))
        assert 0.9 <= slope <= 1.1 and abs(error) <= 0.05 and cosine >= 0.995
        np.testing.assert_allclose([slope, predicted, error, cosine],
                                   [row["slope"], row["predicted"], row["relative"], row["cosine"]],
                                   rtol=0., atol=1e-12)
