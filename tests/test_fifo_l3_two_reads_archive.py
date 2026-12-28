"""Reconstruct every passive read by aging the two point-sample streams."""

from hashlib import file_digest
import json
from pathlib import Path

import numpy as np


def test_two_reads_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    record = directory / "fifo_l3_two_reads_2026-12-28.json"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "ffb6a86f61886c0ddabe2ee8b55d6b6ede56f718"
    assert (data["outcome"], data["count"], data["lag"]) == ("spatial-contrast", 1589, 397)
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    paths = np.load(source, allow_pickle=False)
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert raw.shape == (2, 8, 1986, 2) and np.isfinite(raw).all() and raw.min() > 0
    assert len(data["rows"]) == 16
    info = json.loads(source.with_suffix(".json").read_bytes())
    radius, theta = 0.9448058117057436, 0.007906661462435524
    # Uniform phase quadrature in Fourier space, independent of the Bessel expansion.
    k = np.arange(512)
    sq = 2*radius**2*(1-np.cos(2*np.pi*k/512))
    coeff = np.fft.rfft(3.5*np.exp(-sq/18)-np.exp(-sq/2))/512
    w = 0.005*0.995**np.arange(2400)
    mode = np.arange(64)
    power = abs(coeff[:64]*(np.exp(1j*theta*np.outer(mode, np.arange(2400))) @ w))**2
    delta = [0., np.pi, np.pi-397*theta]
    prediction = 1+2*power[1:] @ np.cos(np.outer(mode[1:], delta))/power[0]
    np.testing.assert_allclose(prediction, data["prediction"], rtol=0., atol=1e-13)
    for idx, row in enumerate(data["rows"]):
        arm, i = divmod(idx, 8)
        name = ("driven", "silent")[arm]
        origin = info[name][i]
        assert (row["arm"], row["seed"], row["outcome"]) == (name, origin["seed"], "spatial-contrast")
        path = paths[arm, i]
        angle = origin["sign"]*397*theta
        c, s = np.cos(angle), np.sin(angle)
        rot = np.array([[c, -s], [s, c]])
        center = np.linalg.solve(np.eye(2)-rot, path[2399]-rot@path[2002])
        np.testing.assert_allclose(center, row["center"], rtol=0., atol=1e-14)
        mask = path[2400:3989, 0] < center[0]
        assert 0.45 <= mask.mean() == row["share"] <= 0.55 and not (mask & ~mask).any()
        for j, dx in enumerate((-radius, radius)):
            x, y = (path-center-[dx, 0.]).T
            sq = x*x+y*y
            stream = 3.5*np.exp(-sq/18)-np.exp(-sq/2)
            reconstructed = np.convolve(stream, w, "valid")[1:1987]
            np.testing.assert_allclose(reconstructed, raw[arm, i, :, j], rtol=0., atol=1e-13)
        left, right = raw[arm, i].T
        a = left[:1589]
        values = np.array([1+np.mean((a-a.mean())*(b-b.mean()))/(a.mean()*b.mean())
                           for b in (a, right[:1589], right[397:])])
        np.testing.assert_allclose(values, row["measured"], rtol=0., atol=1e-14)
        assert values[0] > 1.0001 and values[1] < 0.99995 and values[2] > 1.0001
        assert abs(values-prediction).max() < 1e-5
        assert abs(abs(values-prediction).max()-row["error"]) < 1e-13
