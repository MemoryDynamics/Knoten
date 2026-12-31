"""Verify the stored forces, symmetry and projected starting moments independently."""

from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pytest


FILE = (Path(__file__).resolve().parents[1]/"reports/project/meta/preregistration"
        /"fifo_hidden_assignment_2026-12-31.json")
N = 256
W = np.array([[0.5, 0.25, 0.125]]+[[0.25, 0.1875, 0.140625]]*4)


@pytest.fixture(scope="module")
def record():
    info = json.loads(FILE.read_bytes())
    raw = FILE.with_suffix(".npy")
    assert info["head"] == "716e0d8f1315b25e8be316638a2eebb557d08679"
    assert sha256(raw.read_bytes()).hexdigest() == info["raw_sha256"] == (
        "9bbeb48984c05c50e2dc278219311e4d14395008b05197592123684f59343fc6"
    )
    paths = np.load(raw, allow_pickle=False)
    assert paths.shape == (4, N+1, 5, 2)
    assert info["cases"] == ["CC", "FF", "FC", "CF"]
    return info, paths


def initial(case):
    # The y centroid of each type was shifted to their common midpoint.
    delay = W @ np.arange(3)/W.sum(axis=1)
    y = (delay-(delay[0]+delay[1])/2)/(8*N)
    x = np.array([0., -1., -1., 1., 1.])
    u = np.array([0., -1., 1., -1., 1.])/(4*N)
    v = 2*u.copy()
    for j in (0, 1):
        if case[j] == "F":
            v[2*j+1:2*j+3] *= -1
    return np.stack([np.column_stack((x+shift, y-age/(8*N)))
                     for age, shift in enumerate((0., u, v))])


def test_ages_and_projected_velocity(record):
    info, _ = record
    base = initial("CC")
    for case in info["cases"]:
        state = initial(case)
        np.testing.assert_array_equal(state[:2], base[:2])
        np.testing.assert_array_equal(np.sort(state[:, :, 0]), np.sort(base[:, :, 0]))
        np.testing.assert_array_equal(state[:, :, 1], base[:, :, 1])
        v = (state[:-1, 1:, 0]-state[1:, 1:, 0])*N
        projected = (v[0]+0.3*v[1])/1.3
        assert projected.sum() == pytest.approx(0.)
        for side, label in enumerate(case):
            width = 1/4 if label == "C" else 1/52
            np.testing.assert_allclose(projected[2*side:2*side+2], [width, -width])


def test_synchronous_forces_and_second_read(record):
    info, paths = record
    for case, path in zip(info["cases"], paths, strict=True):
        init = initial(case)
        np.testing.assert_allclose(path[0], init[0], atol=1e-16, rtol=0.)
        padded = np.concatenate((init[:0:-1], path[:-1]))
        old = np.stack((padded[2:], padded[1:-1], padded[:-2]), axis=2)
        d = path[:-1, :, None, None, :]-old[:, None]
        sq = (d*d).sum(axis=-1)
        coeff = W*(np.exp(-sq/2)-7/18*np.exp(-sq/18))
        forces = (coeff[..., None]*d).sum(axis=3)
        self_force = forces[:, np.arange(5), np.arange(5)]
        own = np.array([36/11]+[192/55]*4)
        rhs = self_force*own[:, None]+(forces.sum(axis=2)-self_force)/(4*N**2)
        np.testing.assert_allclose(np.diff(path, axis=0), rhs, atol=2e-15, rtol=0.)
        # Only the newest B marks break the balance at this read.
        r = path[1, 0]-path[1, 1:]
        s = (r*r).sum(axis=1)
        new_only = r[:, 0] @ (np.exp(-s/2)-7/18*np.exp(-s/18))/(16*N**2)
        assert abs(path[2, 0, 0]-new_only) < 1e-19


def test_reconstruct_decision(record):
    info, paths = record
    reader = paths[:, :, 0]
    x = reader[:, :, 0]
    assert np.ptp(reader[:, 1], axis=0).max() <= 1e-14
    assert abs(x[:, 1]).max() <= 1e-14
    assert abs(x[:2]).max() <= 1e-9
    assert abs(reader[2]-reader[3]*[-1., 1.]).max() <= 1e-9
    contrast = (x[2]-x[3])/2
    coefficient = (2*np.exp(-1/2)-7*26/1458*np.exp(-1/18))*3/800
    assert info["coefficient"] == pytest.approx(coefficient, rel=1e-13)
    assert abs(contrast[2]*N**4/coefficient-1.) <= 0.01
    assert info["checks"]["second"] == pytest.approx(contrast[2], abs=1e-24)
    speed = N*(contrast[-1]-contrast[-2])
    assert speed == pytest.approx(info["checks"]["final_speed"], rel=1e-11)
    assert speed > 1e-5 and info["outcome"] == "retained"
