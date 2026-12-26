"""Passive distance reconstruction and a fixed visible intervention on native FIFO."""

import argparse
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.kernels import exponential_memory_weights


def reconstruct(prefix, weights):
    """Return hidden Gram matrix at the penultimate write, newest slot as origin.

    The prefix is chronological. Unit repulsive Gaussian and unit gain.
    No hidden coordinate or post-intervention read is an input.
    """
    m = len(weights) - 1
    if m < 1 or len(prefix) != 2*m+1 or not np.isfinite(prefix).all():
        raise ValueError("expected H visible initial positions plus H-1 writes")
    distances = np.zeros((m+1, m+1))
    conditions = []
    for n in range(m):
        i = m+n
        basis = prefix[i]-prefix[i-m:i][::-1]
        step = prefix[i+1]-prefix[i]
        c, _, rank, singular = np.linalg.lstsq(basis.T, step, rcond=None)
        if rank != m or not np.all(c > 0) or not np.all(weights[1:] > 0):
            raise ValueError("unidentifiable or non-repulsive visible history")
        if np.max(np.abs(c @ basis-step)) > 1e-12:
            raise ValueError("step outside visible span")
        conditions.append(float(singular[0]/singular[-1]))
        # Only pairs within the final observed window [-1,...,m-1] are needed.
        j = m-1-n
        hidden_sq = -2*np.log(c/weights[1:])-np.sum(basis**2, axis=1)
        distances[j, j+1:] = hidden_sq[:n+1]
    distances += distances.T
    diagonal = distances[0, 1:]
    gram = (diagonal[:, None]+diagonal[None, :]-distances[1:, 1:])/2
    if not np.isfinite(gram).all() or np.linalg.eigvalsh(gram)[0] < -1e-11:
        raise ValueError("inconsistent hidden distances")
    return gram, max(conditions)


def reduced_write(history, gram, weights):
    offsets = history[0]-history[1:]
    c = weights[1:]*np.exp(-0.5*(np.sum(offsets**2, axis=1)+np.diag(gram)))
    head = history[0]+c @ offsets
    transform = np.eye(len(c), k=-1)+c[None, :]
    return np.vstack((head, history[:-1])), transform @ gram @ transform.T


def forecast(prefix, weights, kick, steps):
    """Predict all three arms before reading any native continuation."""
    gram, condition = reconstruct(prefix, weights)
    window = prefix[-len(weights)-1:-1][::-1]
    baseline, gram = reduced_write(window, gram, weights)
    if np.max(np.abs(baseline[0]-prefix[-1])) > 1e-12:
        raise ValueError("reconstruction misses final visible write")
    driven = baseline.copy()
    driven[0] += kick
    replay = driven.copy()
    live_gram = gram
    paths = []
    for _ in range(steps):
        replay, _ = reduced_write(replay, gram, weights)
        driven, live_gram = reduced_write(driven, live_gram, weights)
        baseline, gram = reduced_write(baseline, gram, weights)
        paths.append([baseline[0], driven[0], replay[0]])
    return np.array(paths), condition


def native(history, config, weights, count, playback=None):
    state = history.copy()
    rng = np.random.default_rng(0)  # Draws multiplied by zero in the native update.
    records = []
    for i in range(count):
        head = core.finite_memory_step(state[0], state, weights, config, rng=rng)
        if playback is not None:
            head[2:] = playback[i, 2:]
        core.update_history(state, head, len(state))
        records.append(head)
    return np.array(records), state


def arm(sign):
    cfg = core.SimulationConfig(
        dim=3, alpha=0.5, max_memory=3, epsilon=0., eta=1., amplitude_att=0.,
    )
    weights = exponential_memory_weights(cfg.alpha, core.memory_horizon(cfg),
                                         memory_mass=cfg.memory_mass)
    start = np.array([[0., 0., 0.], [-1., 0., 1.], [0., -1., sign]])
    passive, state = native(start, cfg, weights, 2)
    prefix = np.vstack((start[::-1], passive))[:, :2].copy()
    kick = np.array([0.5, 0.])
    prediction, condition = forecast(prefix, weights, kick, 3)

    baseline, _ = native(state, cfg, weights, 3)
    state[0, :2] += kick
    live, _ = native(state, cfg, weights, 3)
    replay, _ = native(state, cfg, weights, 3, playback=baseline)
    observation = np.stack((baseline, live, replay), axis=1)[:, :, :2]
    return {
        "sign": sign, "prefix": prefix.tolist(), "max_condition": condition,
        "predicted": prediction.tolist(), "observed": observation.tolist(),
        "max_visible_error": float(np.max(np.abs(prediction-observation))),
        "first_visible_gap": float(np.max(np.abs(live[0, :2]-replay[0, :2]))),
        "delayed_y_gap": float(live[1, 1]-replay[1, 1]),
        "renewed_y_gap": float(live[2, 1]-replay[2, 1]),
    }


def audit():
    head = check_output(["git", "rev-parse", "HEAD"], cwd=Path(__file__).resolve().parents[3],
                        text=True).strip()
    arms = [arm(s) for s in (1, -1)]
    delta = np.subtract(arms[0]["prefix"], arms[1]["prefix"])
    matched = float(np.max(np.abs(delta[:-1])))
    split = float(abs(delta[-1, 1]))
    valid = matched <= 1e-12 and split > 1e-6 and all(
        row["max_condition"] < 100 and row["max_visible_error"] <= 1e-11
        and row["first_visible_gap"] <= 1e-12 and row["delayed_y_gap"] > 1e-9
        for row in arms
    )
    return {"head": head, "path_columns": ["passive", "live", "replay"],
            "arms": arms, "matched_prefix_error": matched, "passive_y_split": split,
            "outcome": "predicted-delayed-feedback" if valid else "inconclusive"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(audit(), handle, indent=2, allow_nan=False)
        handle.write("\n")
