"""Relative motion under a common mean of two autonomous L3 memory traces."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.kernels import double_gaussian_hessian
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, RADIUS, Zero


DELTA = RADIUS * 1e-10
SEEDS = (403000, 607000)


def transverse(history, weights, cfg):
    """Receiver derivative for a difference. Age zero is included."""
    hess = double_gaussian_hessian(
        history[0], history, weights, sigma_rep=cfg.sigma_rep, sigma_att=cfg.sigma_att,
        amplitude_rep=cfg.amplitude_rep, amplitude_att=cfg.amplitude_att,
        deposition_kernel=cfg.deposition_kernel, deposition_sigma=cfg.deposition_sigma,
    )
    return np.eye(cfg.dim) - cfg.eta*hess


def predict(path, weights, cfg):
    h = len(weights)
    if path.shape != (2*h, cfg.dim):
        raise ValueError("two full windows required")
    product = np.eye(cfg.dim)
    area = np.empty(h)
    for i in range(h):
        step = transverse(path[i:i+h][::-1], weights, cfg)
        area[i] = np.linalg.det(step)
        product = step @ product
    return product, area


def evolve(pair, weights, cfg, shared, count):
    """Return both heads; all reads precede both writes."""
    state = pair.copy()
    h = len(weights)
    if state.shape != (2, h, cfg.dim):
        raise ValueError("two aligned histories required")
    w = np.tile(weights/2, 2) if shared else weights
    paths = np.empty((count, 2, cfg.dim))
    for heads in paths:
        for i, history in enumerate(state):
            sources = state.reshape(2*h, cfg.dim) if shared else history
            heads[i] = core.finite_memory_step(history[0], sources, w, cfg, rng=Zero)
        for history, head in zip(state, heads, strict=True):
            core.update_history(history, head, h)
    if not np.isfinite(paths).all():
        raise ArithmeticError("nonfinite pair")
    return paths


def classify(product, area, measured):
    singular = np.linalg.svd(product, compute_uv=False)
    error = float(np.linalg.norm(measured-product, 2)/singular[0])
    if not np.isfinite(error) or not np.isfinite(area).all():
        raise ArithmeticError("invalid response")
    if error > 0.01:
        outcome = "inconclusive"
    elif area.min() > 1.009 and singular[-1] > 1000:
        outcome = "expansion"
    elif singular[0] < 0.99:
        outcome = "contraction"
    else:
        outcome = "inconclusive"
    return dict(predicted=product.tolist(), measured=measured.tolist(), relative_error=error,
                min_det=float(area.min()), max_det=float(area.max()),
                singular=singular.tolist(), outcome=outcome)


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
                or tuple(info["silent"][i]["seed"] for i in (0, 4)) != SEEDS):
            raise ValueError("unexpected archive")
    paths = np.load(source, allow_pickle=False)[1, [0, 4]]
    if paths.shape != (2, 2*HORIZON, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    w = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    predictions = [predict(path, w, CFG) for path in paths]
    raw = np.empty((2, 2, 2, HORIZON, 2, 2))
    control = 0.
    for arm, shared in enumerate((False, True)):
        for i, path in enumerate(paths):
            for axis, vector in enumerate(np.eye(2)):
                shift = DELTA*np.stack((vector, -vector))
                starts = path[:HORIZON][::-1] + shift[:, None, :]
                branch = evolve(starts, w, CFG, shared, HORIZON)
                raw[arm, i, axis] = branch
                if not shared:
                    reference = path[HORIZON:, None, :] + shift
                    control = max(control, float(abs(branch-reference).max()/DELTA))
                    if control > 0.01:
                        raise ArithmeticError("independent translation control failed")
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    rows = []
    for i, seed in enumerate(SEEDS):
        endpoints = raw[1, i, :, -1]
        measured = (endpoints[:, 0]-endpoints[:, 1]).T/(2*DELTA)
        rows.append(dict(seed=seed, **classify(*predictions[i], measured)))
    verdicts = {row["outcome"] for row in rows}
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                delta=DELTA, raw_sha256=digest, control=control, rows=rows,
                outcome=verdicts.pop() if len(verdicts) == 1 else "inconclusive")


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
