"""Reconstruct the L3 gate from raw stored positions, without rerunning the model."""

from hashlib import file_digest
import json
from math import cos, sin, sqrt
from pathlib import Path

import numpy as np


def test_switch_off_archive():
    root = Path(__file__).resolve().parents[1]
    directory = root / "reports/project/meta/preregistration"
    record = directory / "fifo_l3_switch_off_2026-12-27.json"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "3bde93b28e936d6240fea938edc675d2b1cd6862"
    assert (data["cutoff"], data["horizon"], data["lag"]) == (12000, 2400, 199)
    assert data["outcome"] == "clock"
    folder = root / "paper/paper_i/evidence/native_empty_formation_gate_2026-12-14"
    for path, digest in [(record.with_suffix(".npy"), data["future_sha256"]),
                         (folder/"empty_positions.npy", data["archive_sha256"]["empty_positions.npy"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    old = np.load(folder/"empty_positions.npy", allow_pickle=False).reshape(8, 12001, 2)
    future = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert future.shape == (2, 8, 4800, 2) and np.isfinite(future).all()
    theta, radius, eps = data["theta"], data["radius"], data["epsilon"]
    speed = 2*radius*sin(theta/2)
    for arm, block in zip(("driven", "silent"), future, strict=True):
        assert [row["seed"] for row in data[arm]] == [*range(403000, 403004), *range(607000, 607004)]
        assert [row["sign"] for row in data[arm]] == [-1, -1, -1, -1, 1, -1, 1, 1]
        for i, (path, row) in enumerate(zip(block, data[arm], strict=True)):
            x = np.concatenate(([old[i, -1, 0]], path[:, 0]))
            v = np.diff(x)
            # Independent cosine / sine basis and third-order position difference.
            a = v[2399]
            b = (a*cos(199*theta)-v[2200])/sin(199*theta)
            phase = np.arange(1, 2401)*theta
            prediction = a*np.cos(phase)+b*np.sin(phase)
            residual = (x[2401:]-x[2398:-3])-(1+2*cos(theta))*(x[2400:-1]-x[2399:-2])
            errors = np.array([np.linalg.norm(residual), np.linalg.norm(v[2400:]-prediction)])
            errors /= sqrt(2400)*eps
            np.testing.assert_allclose(errors, [row["late_residual"], row["forecast_error"]],
                                       rtol=0., atol=1e-8)
            if arm == "silent":
                assert max(errors) < 0.1 and row["state"] == "clock"
            else:
                assert min(errors) > sqrt(0.5) and row["state"] == "residual"

            dx, dy = np.diff(path[2399:], axis=0).T
            length = np.hypot(dx, dy)/speed
            cross = dx[:-1]*dy[1:]-dy[:-1]*dx[1:]
            dot = dx[:-1]*dx[1:]+dy[:-1]*dy[1:]
            turns = np.arctan2(cross, dot).mean()/(row["sign"]*theta)
            assert np.all((length >= 0.9) & (length <= 1.1))
            assert 0.9 <= turns <= 1.1 and 0.9 <= np.linalg.norm(dx)/sqrt(1200)/speed <= 1.1
            # A single explicit circle alignment suffices for the upper limit on D0.
            points = path[-2400:, 0]+1j*path[-2400:, 1]
            unit = np.exp(1j*row["sign"]*phase)
            center = np.average(points-unit*np.mean(points/unit))
            amplitude = np.mean((points-center)/unit)
            circle = center+radius*amplitude/abs(amplitude)*unit
            assert np.max(abs(points-circle)) < 0.01*radius
