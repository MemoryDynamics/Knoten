"""Check recorded phase means with the harmonic series, not the pair update."""

from hashlib import file_digest
import json
from math import exp, factorial, fsum
from pathlib import Path

import numpy as np


def coefficient(z, m):
    return exp(-z)*fsum((z/2)**(m+2*j)/(factorial(j)*factorial(m+j)) for j in range(14))


def test_phase_mean_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    record = directory / "fifo_l3_phase_mean_2026-12-28.json"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "a4206ba3c02a161f5ea5e9ebb36d03fa349f1204"
    assert data["outcome"] == "loss"
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    paths = np.load(source, allow_pickle=False)[1]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert raw.shape == (8, 12, 3) and np.isfinite(raw).all()
    assert abs(raw[:, :3, :2]-np.diff(paths[:, -2:], axis=1)).max() < 1e-13
    radius, theta, q = 0.9448058117057436, 0.007906661462435524, 0.995
    groups = [[0], [0, 0], [0, 60], [0, 120], [0, 180], [0, 120, 240]]
    angles = np.radians(np.concatenate(groups))
    np.testing.assert_allclose(angles, np.concatenate(data["angles"]))
    ideal = np.zeros(6)
    for m in range(1, 21):
        factor = coefficient(radius**2, m)-3.5*coefficient(radius**2/9, m)
        r = q*np.exp(1j*m*theta)
        sine = ((1-q)*(1-r**2400)/(1-r)).imag
        moments = np.array([abs(np.mean(np.exp(1j*m*np.radians(g))))**2 for g in groups])
        ideal += (0.15/radius)*m*factor*sine*moments
    info = json.loads(source.with_suffix(".json").read_bytes())["silent"]
    for row, origin, path, samples in zip(data["rows"], info, paths, raw, strict=True):
        assert (row["seed"], row["sign"]) == (origin["seed"], origin["sign"])
        assert row["outcome"] == "loss"
        history = path[-2401:-1][::-1]
        z = history[:, 0]+1j*history[:, 1]
        rotation = np.exp(-1j*row["sign"]*theta*np.arange(2400))
        normal = (z[0]-z[1])/(1-rotation[1])
        normal /= abs(normal)
        deviation = max(abs(z-z[0]-radius*normal*(rotation-1)))
        assert deviation < 4e-5 and abs(deviation-row["deviation"]) < 1e-12
        axes = 1j*row["sign"]*normal*np.exp(1j*angles)
        forward = ((samples[:, 0]+1j*samples[:, 1])*axes.conj()).real
        np.testing.assert_allclose(forward, samples[:, 2], rtol=0., atol=1e-13)
        means = np.array([np.mean(block) for block in np.split(forward, [1, 3, 5, 7, 9])])
        np.testing.assert_allclose(means, row["means"], rtol=0., atol=1e-13)
        np.testing.assert_allclose(means, ideal, rtol=0., atol=0.105*deviation+1e-13)
        ratios = (means[0]-means[2:])/[0.25, 0.75, 1, 1]
        np.testing.assert_allclose(ratios, row["ratios"], rtol=0., atol=1e-13)
        assert ratios.min() >= 0.0011
        assert abs(3*means[5]-4*means[3]+means[0]) < 1e-13
