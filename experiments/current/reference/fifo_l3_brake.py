"""Passive brake at the L3 head: distinguish persistence of motion from rotation."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, Zero, continue_path


SEEDS = (403000, 403001, 403002, 403003, 607000, 607001, 607002, 607003)
ARMS = (("control", 0.5, 2), ("near", 1.01, 10))


def brake(gain):
    weights = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    moment = float(weights @ np.arange(HORIZON))
    effective = gain/((11/18)*moment)
    gamma = (CFG.eta/effective-1)/CFG.alpha
    if not 0 < effective < CFG.eta:
        raise ValueError("load must strictly decrease the mobility")
    return replace(CFG, eta=effective), gamma


def blocks(prefix, future, gamma, horizon):
    if (len(prefix) < horizon or len(future) % horizon or not len(future)
            or not np.isfinite(future).all()):
        raise ValueError("whole windows required")
    speed = np.linalg.norm(np.diff(future, axis=0, prepend=prefix[-1:]), axis=1)
    peak = float(np.linalg.norm(np.diff(prefix[-horizon:], axis=0), axis=1).max())
    series = speed.reshape(-1, horizon)
    return dict(initial_peak=peak, peaks=series.max(axis=1).tolist(),
                work=(gamma*np.sum(series**2, axis=1)).tolist())


def passive_check(stats):
    peak = stats["initial_peak"]
    return peak > 0. and all(value <= peak*0.5**k+1e-13
                             for k, value in enumerate(stats["peaks"], 1))


def cone(history):
    """Test the final H-1 velocities against the direction of their sum."""
    horizon = len(history)
    chord = history[-1]-history[0]
    distance = float(np.linalg.norm(chord))
    if distance == 0.:
        return dict(entered=False, distance=0.)
    axis = chord/distance
    velocity = np.diff(history, axis=0)
    along = horizon*(velocity @ axis)
    cross = horizon*abs(velocity @ np.array([-axis[1], axis[0]]))
    longest = float(horizon*np.linalg.norm(velocity, axis=1).max())
    smallest = float(along.min())
    clearance = float(np.min(0.1*along-cross))
    return dict(entered=smallest > 0.30 and longest < 0.68 and clearance > 0.,
                distance=distance, min_forward=smallest, max_speed=longest,
                side_margin=clearance)


def outcome(rows):
    if all(r["cone"]["entered"] for r in rows):
        return "directed"
    if all(r["near"]["peaks"][-1] <= 0.001*r["near"]["initial_peak"] for r in rows):
        return "decayed-window"
    return "inconclusive"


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
                or info["outcome"] != "clock" or core.memory_horizon(CFG) != HORIZON
                or tuple(r["seed"] for r in info["silent"]) != SEEDS):
            raise ValueError("unexpected archive")
    past = np.load(source, allow_pickle=False)[1, :, -HORIZON:]
    if past.shape != (8, HORIZON, 2) or not np.isfinite(past).all():
        raise ValueError("invalid paths")
    raw = np.empty((), dtype=[(name, "<f8", (len(past), count*HORIZON, 2))
                              for name, _, count in ARMS])
    rows = [dict(seed=seed) for seed in SEEDS]
    loads = {}
    for name, gain, count in ARMS:
        cfg, gamma = brake(gain)
        loads[name] = dict(gain=gain, gamma=gamma, eta=cfg.eta, windows=count)
        for prefix, row, future in zip(past, rows, raw[name], strict=True):
            future[:] = continue_path(prefix, cfg, len(future), Zero)
            row[name] = blocks(prefix, future, gamma, HORIZON)
        if name == "control" and not all(passive_check(row[name]) for row in rows):
            raise ArithmeticError("passive envelope violated; near arm not started")
    for row, future in zip(rows, raw["near"], strict=True):
        row["cone"] = cone(future[-HORIZON:])
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, loads=loads, rows=rows, outcome=outcome(rows))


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
