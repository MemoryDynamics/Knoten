"""Two prescribed displacements on L3 paths; evaluate native Gaussian densities only."""

import argparse
import json
from math import exp, fsum, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_pair_readout_alias import (
    ARCHIVE, DIGESTS, END, HORIZON, START, load_verified,
)


BASE = "9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef"
GAP = 200
EPS = 6.680785963615917e-06
CONFIG = core.SimulationConfig(
    steps=END, dim=2, epsilon=EPS, eta=0.075, alpha=0.005, memory_mass=1.,
    sigma_rep=1., sigma_att=3., amplitude_rep=1., amplitude_att=3.5,
    deposition_kernel="delta", memory_factor=12., max_memory=HORIZON,
)


class Zero:
    """Request the conditional mean, without drawing a random number."""

    @staticmethod
    def normal(size):
        return np.zeros(size)


def first_turn(x, start, last):
    """Use only the past and present at the first reversal on the even grid."""
    for t in range(start, last + 1, 2):
        if (x[t] - x[t-2]) * (x[t-2] - x[t-4]) <= 0:
            return t
    return None


def shifts(sign, control=False):
    return sign * EPS * np.array([0.75 if control else -0.75, 1.])


def contrasts(x, offsets, gap=GAP):
    """Maximum fundamental through expiry, second harmonic at the second write."""
    if not 0 < gap < HORIZON:
        raise ValueError("the two writes must coexist")
    alpha = CONFIG.alpha
    r = 1 - alpha
    j = np.array([1., 2.])[:, None]
    writes = np.exp(-1j*j*x) * np.expm1(-1j*j*offsets)
    rms = np.sqrt(-np.expm1(-(EPS*j[:, 0])**2))
    both = abs(r**gap * writes[:, 0] + writes[:, 1])
    low = max(abs(writes[0, 0]), both[0], r**(HORIZON-gap)*abs(writes[0, 1]))
    return float(low / rms[0]), float(both[1] / rms[1])


def residuals(path, first, last, config):
    """Return all required innovations, including the last affected transition."""
    horizon = core.memory_horizon(config)
    if not horizon <= first <= last < len(path):
        raise ValueError("missing full prehistory or tail")
    w = core.exponential_memory_weights(config.alpha, horizon, memory_mass=config.memory_mass)
    values = np.empty((last-first+1, config.dim))
    for t in range(first, last+1):
        history = path[t-horizon:t][::-1]
        mean = core.finite_memory_step(history[0], history, w, config, rng=Zero)
        values[t-first] = (path[t] - mean) / config.epsilon
    if not np.isfinite(values).all():
        raise ArithmeticError("nonfinite innovations")
    return values


def density_change(before, after):
    change = after - before
    log_ratio = -0.5 * fsum((change * (before + after)).ravel())
    return log_ratio, sqrt(fsum((change * change).ravel()))


def summarize(path, seed):
    turn = first_turn(path[:, 0], START, END-HORIZON-GAP-2)
    if turn is None:
        return {"seed": seed, "turn": None, "hit": False}
    first, second = turn+2, turn+2+GAP
    times = [first, second]
    x = path[times, 0]
    before = residuals(path, first, second+HORIZON, CONFIG)
    branches = []
    for sign in (-1, 1):
        alternative = path.copy()
        alternative[times, 0] += shifts(sign)
        low, high = contrasts(x, alternative[times, 0]-x)
        control_low, control_high = contrasts(x, shifts(sign, control=True))
        after = residuals(alternative, first, second+HORIZON, CONFIG)
        log_ratio, norm = density_change(before, after)
        if not np.isfinite([low, high, control_low, control_high, log_ratio, norm]).all():
            raise ArithmeticError("nonfinite contrast or density")
        if norm > (sqrt(2) + 2*5/48)*1.25 + 1e-6:
            raise ArithmeticError("cost exceeds analytic envelope")
        branches.append(dict(sign=sign, low=low, high=high, control_low=control_low,
                             control_high=control_high, log_ratio=log_ratio, norm=norm))
    overlap = fsum(exp(min(0., b["log_ratio"])) for b in branches)/2
    hit = overlap >= 0.10 and all(
        b["low"] <= 0.95 and b["high"] >= 1.05
        and b["control_low"] >= 1.05 and b["control_high"] <= 1.
        for b in branches
    )
    return dict(seed=seed, turn=turn, branches=branches, overlap=overlap, hit=hit)


def audit(root):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local native core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    info = load_verified(root / ARCHIVE)
    if info["epsilon"] != EPS or core.memory_horizon(CONFIG) != HORIZON:
        raise ValueError("configuration mismatch")
    result = dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                  archive_sha256=DIGESTS, gap=GAP, epsilon=EPS, outcome="inconclusive")
    for arm in ("prepared", "empty"):
        paths = np.load(root / ARCHIVE / f"{arm}_positions.npy", allow_pickle=False)
        if paths.shape != (2, 4, END+1, 2) or not np.isfinite(paths).all():
            raise ValueError("invalid paths")
        rows = [summarize(path, seed) for panel, seeds in zip(paths, info["seeds"], strict=True)
                for path, seed in zip(panel, seeds, strict=True)]
        result[arm] = rows
        if not all(row["hit"] for row in rows):
            result["unresolved_arm"] = arm
            return result
    result["outcome"] = "finite-tolerance-mimic"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
