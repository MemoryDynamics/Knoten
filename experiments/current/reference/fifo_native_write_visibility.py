"""Read-only detectability audit for the native expired-mark control."""

import json
from hashlib import file_digest
from math import ceil, erf, exp, sqrt
from pathlib import Path

import numpy as np
from scipy.special import ndtri


ECHO = Path("reports/dynamics/rotation/native_expired_mark_echo_2026-12-14")
FORMATION = Path("paper/paper_i/evidence/native_empty_formation_gate_2026-12-14")
HASHES = {
    ECHO/"summary.json": "2f872340a6cf1cf6d17bd216fdae01461dfeaeaa95f4dc14debf0850ba1088ae",
    ECHO/"positions.npy": "55530f93825eb15d3c6b03d197f8f07d30df0f0dce8f042652b922688d845024",
    FORMATION/"summary.json": "1a88982261893adf608c41400ec6f3f8f03569cef48bdaa238d5c3a7cb2c6294",
}


def oldest_mark_tv(contrast, epsilon, trials=1):
    if not (contrast >= 0 and epsilon > 0 and trials >= 1):
        raise ValueError("a nonnegative contrast and positive noise and trial count are required")
    return erf(sqrt(trials)*contrast/(2*sqrt(2)*epsilon))


def oldest_mark_trials(contrast, epsilon, accuracy):
    if not (contrast > 0 and epsilon > 0 and .5 < accuracy < 1):
        raise ValueError("positive contrast/noise and an accuracy strictly between .5 and 1 are required")
    return ceil((2*epsilon*ndtri(accuracy)/contrast)**2)


def cohort_budget(shifts, weights, epsilon, eta, hessian_bound):
    """Uniform KL and TV bounds for all future writes, with the head fixed."""
    shifts, weights = np.asarray(shifts, dtype=float), np.asarray(weights, dtype=float)
    if (shifts.ndim != 1 or shifts.shape != weights.shape or shifts.size == 0
            or not np.isfinite(shifts).all() or not np.isfinite(weights).all()
            or shifts[0] != 0 or np.min(shifts) < 0 or np.min(weights) < 0
            or not np.isfinite([epsilon, eta, hessian_bound]).all() or epsilon <= 0 or hessian_bound < 0):
        raise ValueError("need finite age-ordered norms and weights and the same head")
    drifts = abs(eta)*hessian_bound*np.array([shifts[:len(weights)-k]@weights[k:] for k in range(len(weights))])
    kl = float((drifts@drifts)/(2*epsilon**2))
    return {"drift_bounds": drifts, "kl_bound": kl, "tv_bound": min(1., sqrt(kl/2))}


def local_turns(path, center, radius, min_step):
    """Signed 2D turning sine, with no joins across gaps in the local writes."""
    inside = np.linalg.norm(path-center, axis=1) < radius
    steps = np.diff(path, axis=0)
    lengths = np.linalg.norm(steps, axis=1)
    ok = (inside[:-2] & inside[1:-1] & inside[2:]
          & (lengths[:-1] > min_step) & (lengths[1:] > min_step))
    a, b = steps[:-1][ok], steps[1:][ok]
    return (a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0])/(lengths[:-1][ok]*lengths[1:][ok])


def audit(root):
    for path, digest in HASHES.items():
        with (root/path).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError(f"archive content changed: {path}")
    echo = json.loads((root/ECHO/"summary.json").read_text(encoding="utf-8"))
    formation = json.loads((root/FORMATION/"summary.json").read_text(encoding="utf-8"))
    paths = np.load(root/ECHO/"positions.npy", allow_pickle=False)
    if (echo["outcome"] != "rigid-echo-counterexample-pass" or len(echo["rows"]) != 2
            or paths.shape != (2, 2, 3001, 2) or not np.isfinite(paths).all()
            or not np.array_equal(paths[:, 0, 0], paths[:, 1, 0])):
        raise ValueError("archived control disagrees with the matched-head contract")
    epsilon, horizon = formation["epsilon"], formation["horizon"]
    if horizon != 2400 or abs(epsilon-1e-4*formation["radius"]*sqrt(.005)) > 1e-18:
        raise ValueError("archived noise or horizon disagrees with the control")
    phi = -exp(-17/2)+(3.5/9)*exp(-17/18)
    contrast = 2*.075*.005*(1-.005)**(horizon-1)*abs(phi)
    raw = np.linalg.norm(paths[:, 0, 1]-paths[:, 1, 1], axis=1)
    if (max(abs(row["impulse"]-contrast) for row in echo["rows"]) > 1e-20
            or max(np.abs(raw-contrast)) > 3e-16):
        raise ValueError("native archived first writes disagree with the analytic contrast")
    tv = oldest_mark_tv(contrast, epsilon)
    n = oldest_mark_trials(contrast, epsilon, .75)
    min_step = .5*formation["radius"]*abs(formation["theta"])
    chiral = []
    for pair, row in zip(paths, echo["rows"], strict=True):
        for label, path in zip(("plus", "minus"), pair, strict=True):
            turn = local_turns(path[-horizon:], path[0], 2.2, min_step)
            if not len(turn):
                raise ValueError("no eligible local triple in the archived B control")
            chiral.append({"seed": row["seed"], "arm": label, "local_triples": len(turn),
                           "median_turn_sine": float(np.median(turn)),
                           "same_sign_fraction": float(np.mean(turn*row["orbit_sign"] > 0))})
    return {"model_noise_std": epsilon, "first_mean_contrast": contrast,
            "max_archived_first_norm_difference": float(max(np.abs(raw-contrast))),
            "whole_future_tv": tv, "best_single_trial_accuracy": .5+.5*tv,
            "first_write_trials_for_75_percent": n,
            "single_carrier_turn_controls": chiral}


if __name__ == "__main__":
    print(json.dumps(audit(Path(__file__).resolve().parents[3]), indent=2, allow_nan=False))
