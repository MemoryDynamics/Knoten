"""Check both parts of the stored result without another controlled run."""

from hashlib import file_digest
import json
from pathlib import Path

import numpy as np


def test_cyclic_work_archive():
    directory = Path(__file__).resolve().parents[1] / "reports/project/meta/preregistration"
    source = directory / "fifo_l3_switch_off_2026-12-27.npy"
    record = directory / "fifo_l3_cyclic_work_2026-12-28.json"
    data = json.loads(record.read_text(encoding="utf-8"))
    assert data["head"] == "f9c2ece19be50b7e54a4a6f11dceca01d1354697"
    assert data["outcome"] == "active-port"
    for path, digest in [(source, data["source"]), (record.with_suffix(".npy"), data["raw_sha256"])]:
        with path.open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == digest
    paths = np.load(source, allow_pickle=False)[1]
    raw = np.load(record.with_suffix(".npy"), allow_pickle=False)
    n, r, alpha = 2400, 0.9448058117057436, 0.005
    step = r/n
    ages = np.arange(n)
    w = alpha*0.995**ages
    mu = 199-(n+199)*0.995**n
    assert abs(data["first_moment"]-mu) < 1e-10
    assert abs(data["gain"]-0.075*11/18*mu) < 1e-12
    assert raw["cycle"].shape == (2, 4*n, 3)
    # At moving step k+1, the lag is min(age,k) steps. Prefix sums
    # cover ages <= k, a single tail mass covers the rest.
    length = step*ages
    g = length*(np.exp(-length**2/2)-3.5/9*np.exp(-length**2/18))
    drift = np.cumsum(w*g)+g*(np.sum(w)-np.cumsum(w))
    expected_transport = 2*r**2/(n*alpha)
    expected_work = 2*step*np.sum(step-0.075*drift)/alpha
    assert expected_work < -0.75*expected_transport
    for block, eta, work, name in zip(raw["cycle"], (0., 0.075), (expected_transport, expected_work),
                                      ("transport", "work"), strict=True):
        x, f, dw = block.T
        v = np.diff(np.r_[0., x])
        target = np.repeat([step, 0., -step, 0.], n)
        np.testing.assert_allclose(v, target, atol=1e-14, rtol=0.)
        np.testing.assert_allclose(x[-n:], 0., atol=1e-13, rtol=0.)
        np.testing.assert_allclose(f[:n], (step-eta*drift)/alpha, atol=1e-12, rtol=0.)
        np.testing.assert_allclose(f[:2*n], -f[2*n:], atol=1e-12, rtol=0.)
        np.testing.assert_allclose(f*v, dw, atol=1e-15, rtol=0.)
        assert abs(dw.sum()-work) < 1e-12 and abs(data[name]-work) < 1e-12

    assert raw["potential"].shape == (8, n, 3)
    metadata = json.loads(source.with_suffix(".json").read_bytes())["silent"]
    for path, block, row, origin in zip(paths, raw["potential"], data["rows"], metadata, strict=True):
        before, ahead, after = block.T
        assert row["seed"] == origin["seed"]
        np.testing.assert_array_equal(before[1:], after[:-1])
        # Reconstruct both old-slot reads directly for each actual head.
        for offset, target in [(0, before), (1, ahead)]:
            for i, value in enumerate(target):
                dx, dy = (path[i+n-1+offset]-path[i:i+n]).T
                sq = dx*dx+dy*dy
                potential = w[::-1] @ (np.exp(-sq/2)-3.5*np.exp(-sq/18))
                assert abs(value-potential) < 1e-13
        sq = np.sum((path[n:]-path[:n])**2, axis=1)
        expired = np.exp(-sq/2)-3.5*np.exp(-sq/18)
        update = 0.995*ahead-alpha*(2.5+0.995**n*expired)
        np.testing.assert_allclose(update, after, rtol=0., atol=1e-12)
        drop = before-ahead
        assert np.all(drop >= (1/0.075-0.7)*np.sum(np.diff(path[n-1:], axis=0)**2, axis=1)-1e-12)
        assert drop.sum() > 1 and abs(after[-1]-before[0]) < 0.01*drop.sum()
        np.testing.assert_allclose([row["drop"], row["write"], row["change"]],
                                   [drop.sum(), (after-ahead).sum(), after[-1]-before[0]],
                                   rtol=0., atol=1e-12)
