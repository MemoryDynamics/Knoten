"""Recheck the visible return and the two-sample forecast from archived data."""

from hashlib import file_digest
import json
from pathlib import Path

import numpy as np

from emergenz_knoten.kernels import double_gaussian_hessian


def test_projected_return_archive():
    root = Path(__file__).resolve().parents[1]
    directory = root / "reports/project/meta/preregistration"
    record = directory / "fifo_l3_projected_return_2026-12-28.json"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "51fce1752a8f025272e82199c20d60e8ccbf4e27"
    assert data["outcome"] == "projected-return"
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    paths = np.load(source, allow_pickle=False)[1]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    assert raw.shape == (8, 16, 3, 4)
    theta, h = 0.007906661462435524, 0.9448058117057436/4096
    assert h == data["pulse"]
    steps = 4000+np.rint(np.arange(16)*np.pi/(8*theta)).astype(int)
    np.testing.assert_array_equal(steps, data["steps"])
    np.testing.assert_array_equal(raw[..., 0], raw[..., 2])
    gaps = raw[..., 1]-raw[..., 3]
    measured = (gaps[:, :, 2]-gaps[:, :, 1])/(2*h)
    for i, row in enumerate(data["rows"]):
        x = paths[i, :, 0]
        np.testing.assert_array_equal(raw[i, :, 0, 0], x[steps])
        np.testing.assert_array_equal(raw[i, :, 0, 1], x[steps+1])
        np.testing.assert_array_equal(gaps[i, :, 0], 0.)
        np.testing.assert_allclose(measured[i], row["measured"], rtol=0., atol=1e-14)
        assert 3.7e-5 <= np.linalg.norm(measured[i])/4 <= 4.0e-5 and row["passed"]
        assert max(abs(measured[i]-row["predicted"])) <= 1e-8

        # Fit cosine/sine coefficients by solving the two real increment equations.
        lags = np.array([0, -199])
        matrix = np.column_stack((np.cos(lags*theta)-np.cos((lags-1)*theta),
                                  np.sin(lags*theta)-np.sin((lags-1)*theta)))
        age = np.arange(2400)
        for n, expected in zip(steps, row["predicted"], strict=True):
            a, b = np.linalg.solve(matrix, x[n-1+lags]-x[n-2+lags])
            slopes = []
            for now in (0, 1):
                angle = (now-age)*theta
                history = np.column_stack((a*np.cos(angle)+b*np.sin(angle),
                                           a*np.sin(angle)-b*np.cos(angle)))
                hess = double_gaussian_hessian(
                    history[0], history, 0.005*0.995**age, sigma_rep=1., sigma_att=3.,
                    amplitude_rep=1., amplitude_att=3.5,
                )
                slopes.append(-0.075*hess[0, 1])
            assert abs(np.prod(slopes)-expected) < 1e-14
