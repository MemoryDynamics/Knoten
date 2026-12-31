"""Correlations of two passive potential samples on the same L3 archive."""

import argparse
from hashlib import file_digest
import json
from math import cos, exp, factorial, fsum, pi
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.kernels import double_gaussian_potential
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, RADIUS, THETA


LAG = round(pi/THETA)
COUNT = round(4*pi/THETA)
SEEDS = (403000, 403001, 403002, 403003, 607000, 607001, 607002, 607003)
ARMS = ("driven", "silent")


def circle_prediction():
    """Uniform phase, ideal circle; no positions, phases or fitted coefficients."""
    def coefficient(m, sigma):
        z = (RADIUS/sigma)**2
        return exp(-z)*fsum((z/2)**(m+2*j)/(factorial(j)*factorial(m+j))
                           for j in range(16))

    power = []
    for m in range(21):
        amplitude = (CFG.amplitude_att*coefficient(m, CFG.sigma_att)
                     - CFG.amplitude_rep*coefficient(m, CFG.sigma_rep))
        r = (1-CFG.alpha)*np.exp(1j*m*THETA)
        transfer = CFG.alpha*(1-r**HORIZON)/(1-r)
        power.append(abs(amplitude*transfer)**2)

    def g(angle):
        return 1+2*fsum(p*cos(m*angle) for m, p in enumerate(power[1:], 1))/power[0]

    return np.array([g(0), g(pi), g(pi-LAG*THETA)])


def center_before(prefix, sign):
    if sign not in (-1, 1) or len(prefix) <= LAG:
        raise ValueError("two anchors and a direction required")
    x = complex(*prefix[-1])
    earlier = complex(*prefix[-1-LAG])
    center = x-(x-earlier)/(1-np.exp(-1j*sign*LAG*THETA))
    return np.array([center.real, center.imag])


def score(left, right):
    den = left.mean()*right.mean()
    if left.shape != right.shape or not np.isfinite(den) or den <= 0.:
        raise ValueError("paired samples with positive means required")
    return float((left*right).mean()/den)


def occupation(path, center):
    left = path[HORIZON:HORIZON+COUNT, 0] < center[0]
    share = float(left.mean())
    if not 0.45 <= share <= 0.55 or score(left, ~left) != 0.:
        raise ArithmeticError("disjoint write control unresolved")
    return share


def read_trace(path, center, weights):
    sites = center + np.array([[-RADIUS, 0.], [RADIUS, 0.]])
    trace = np.empty((COUNT+LAG, 2))
    for i, row in enumerate(trace):
        history = path[i+1:i+1+HORIZON][::-1]
        for j, site in enumerate(sites):
            row[j] = -double_gaussian_potential(
                site, history, weights, sigma_rep=CFG.sigma_rep, sigma_att=CFG.sigma_att,
                amplitude_rep=CFG.amplitude_rep, amplitude_att=CFG.amplitude_att,
                deposition_kernel=CFG.deposition_kernel, deposition_sigma=CFG.deposition_sigma,
            )
    return trace


def metrics(trace, prediction):
    if (trace.shape != (COUNT+LAG, 2) or not np.isfinite(trace).all()
            or np.min(trace) <= 0.):
        raise ValueError("positive full trace required")
    left = trace[:COUNT, 0]
    measured = np.array([score(left, left), score(left, trace[:COUNT, 1]),
                         score(left, trace[LAG:, 1])])
    error = float(abs(measured-prediction).max())
    if (error <= 1e-5 and measured[0] > 1.0001 and measured[1] < 0.99995
            and measured[2] > 1.0001):
        outcome = "spatial-contrast"
    elif measured[1] >= 1. or measured[2] <= 1.:
        outcome = "sign-conflict"
    else:
        outcome = "inconclusive"
    return dict(measured=measured.tolist(), error=error, outcome=outcome)


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    prediction = circle_prediction()
    info = json.loads((root/SOURCE).read_bytes())
    source = (root/SOURCE).with_suffix(".npy")
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["future_sha256"] != DIGEST
                or info["outcome"] != "clock" or core.memory_horizon(CFG) != HORIZON
                or any(tuple(row["seed"] for row in info[a]) != SEEDS for a in ARMS)):
            raise ValueError("unexpected archive")
    paths = np.load(source, allow_pickle=False)
    if paths.shape != (2, 8, 2*HORIZON, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    w = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    rows = []
    for a, arm in enumerate(ARMS):
        for i, seed in enumerate(SEEDS):
            path = paths[a, i]
            center = center_before(path[:HORIZON], info[arm][i]["sign"])
            rows.append(dict(arm=arm, seed=seed, center=center.tolist(),
                             share=occupation(path, center)))
    raw = np.empty((2, 8, COUNT+LAG, 2))
    for row, path, trace in zip(rows, paths.reshape(-1, 2*HORIZON, 2),
                                raw.reshape(-1, COUNT+LAG, 2), strict=True):
        trace[:] = read_trace(path, np.array(row["center"]), w)
        row.update(metrics(trace, prediction))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    verdicts = {row["outcome"] for row in rows}
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, lag=LAG, count=COUNT, prediction=prediction.tolist(),
                rows=rows, outcome="sign-conflict" if "sign-conflict" in verdicts else
                "spatial-contrast" if verdicts == {"spatial-contrast"} else "inconclusive")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    dest = parser.parse_args().output
    if dest.with_suffix(".npy").exists():
        raise FileExistsError("raw responses already exist")
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3], dest.with_suffix(".npy")),
                  handle, indent=2, allow_nan=False)
        handle.write("\n")
