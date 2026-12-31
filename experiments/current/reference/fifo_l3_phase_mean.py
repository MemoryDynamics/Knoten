"""One-write phase spread test for equal-gain copies of a stored L3 history."""

import argparse
from hashlib import file_digest
import json
from math import cos, pi, sin
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, RADIUS, THETA, Zero


ANGLES = ((0.,), (0., 0.), (0., pi/3), (0., 2*pi/3), (0., pi), (0., 2*pi/3, 4*pi/3))


def rotation(angle):
    return np.array([[cos(angle), -sin(angle)], [sin(angle), cos(angle)]])


def geometry(history, sign):
    if sign not in (-1, 1):
        raise ValueError("orientation required")
    chord = history[0]-history[1]
    normal = rotation(-sign*(pi-THETA)/2) @ (chord/np.linalg.norm(chord))
    center = history[0]-RADIUS*normal
    tangent = sign*np.array([-normal[1], normal[0]])
    a = THETA*np.arange(len(history))
    ideal = center+RADIUS*(np.outer(np.cos(a), normal)-np.outer(np.sin(a), tangent))
    deviation = float(np.linalg.norm(history-ideal, axis=1).max())
    return center, tangent, deviation


def read(history, weights, center, tangent, angles):
    rotations = np.array([rotation(angle) for angle in angles])
    states = (history-center) @ rotations.transpose(0, 2, 1) + center
    sources = states.reshape(-1, 2)
    w = np.tile(weights/len(angles), len(angles))
    increments = np.array([core.finite_memory_step(x, sources, w, CFG, rng=Zero)-x
                           for x in states[:, 0]])
    return increments, np.sum(increments*(rotations @ tangent), axis=1)


def measure(means, deviation):
    spread = np.array([1-abs(np.mean(np.exp(1j*np.array(a))))**2 for a in ANGLES[2:]])
    ratios = (means[0]-means[2:])/spread
    if not np.isfinite(ratios).all() or not np.isfinite(deviation):
        raise ArithmeticError("nonfinite data")
    if deviation > 4e-5:
        verdict = "inconclusive"
    elif min(ratios) >= 0.0011:
        verdict = "loss"
    elif min(ratios) < 0.0011-1e-10:
        verdict = "conflict"
    else:
        verdict = "inconclusive"
    return dict(deviation=deviation, means=means.tolist(), ratios=ratios.tolist(), outcome=verdict)


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    info = json.loads((root/SOURCE).read_bytes())
    source = (root/SOURCE).with_suffix(".npy")
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["future_sha256"] != DIGEST
                or info["outcome"] != "clock" or core.memory_horizon(CFG) != HORIZON):
            raise ValueError("unexpected archive")
    paths = np.load(source, allow_pickle=False)[1]
    if paths.shape != (8, 2*HORIZON, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    w = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    histories = paths[:, -HORIZON-1:-1][:, ::-1]
    frames = [geometry(history, row["sign"])
              for history, row in zip(histories, info["silent"], strict=True)]
    raw = np.empty((len(paths), sum(map(len, ANGLES)), 3))
    means = np.empty((len(paths), len(ANGLES)))
    start = 0
    for j, angles in enumerate(ANGLES):
        for i, (center, tangent, _) in enumerate(frames):
            inc, forward = read(histories[i], w, center, tangent, angles)
            if j < 2 and np.max(abs(inc-(paths[i, -1]-paths[i, -2]))) > 1e-13:
                raise ArithmeticError("archive or duplicate mismatch")
            raw[i, start:start+len(angles)] = np.column_stack((inc, forward))
            means[i, j] = forward.mean()
        start += len(angles)
    if not np.isfinite(raw).all():
        raise ArithmeticError("nonfinite output")
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    rows = [dict(seed=row["seed"], sign=row["sign"], **measure(means[i], frames[i][2]))
            for i, row in enumerate(info["silent"])]
    verdicts = {row["outcome"] for row in rows}
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, angles=ANGLES, rows=rows,
                outcome="conflict" if "conflict" in verdicts else
                "loss" if verdicts == {"loss"} else "inconclusive")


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
