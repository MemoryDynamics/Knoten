"""Fixed equal-force backgrounds: a silent control and one full cosine period."""

import argparse
from dataclasses import replace
from decimal import Decimal as D, localcontext
from itertools import product
import json
from math import fsum, isfinite
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_three_input_readout import BASE, CFG


CONFIG = replace(CFG, epsilon=CFG.eta)
CYCLE = (1., 0.5, -0.5, -1., -0.5, 0.5)


class Prescribed:
    """Supply consecutive deterministic inputs through the core's innovation interface."""

    def __init__(self, values):
        self.values = iter(values)

    def normal(self, size):
        return np.full(size, next(self.values), dtype=float)


def two_steps(places, drive, config):
    history = np.array([0., *places])[:, None]
    if len(history) != core.memory_horizon(config) or config.dim != 1:
        raise ValueError("need a full one-dimensional memory")
    weights = core.exponential_memory_weights(config.alpha, len(history),
                                              memory_mass=config.memory_mass)
    rng = Prescribed(drive)
    x = core.finite_memory_step(history[0], history, weights, config, rng=rng)
    history, _ = core.update_history(history, x, len(history))
    y = core.finite_memory_step(x, history, weights, config, rng=rng)
    return float(x[0]), float(y[0]-x[0])


def rectangular(values):
    """Delta_A Delta_B, in lexicographic bit order."""
    p, q, r, s = values
    return fsum([p, -q, -r, s])


def matched_pair(u, v, c, first, second):
    """Independent decimal prediction at a common first position."""
    def f(x):
        return x * (-x*x/2).exp()

    x = (D(first)-f(u)/8-f(D(2+c))/16)/16
    common = (D(second)+f(x)/4)/16
    a = [f(x-d)/128 for d in (u, v)]
    b = [f(x+d)/256 for d in (u, v)]
    steps = [common+p+q for p, q in product(a, b)]
    return x, steps, 2*(a[1]-a[0])*(b[1]-b[0])


def measure(drive):
    with localcontext() as ctx:
        ctx.prec = 60
        u = (2*D(4).ln()/15).sqrt()
        v = 4*u
        places = (float(u), float(v))
        pairs = []
        for c in (0, 1):
            x, steps, prediction = matched_pair(u, v, c, *drive)
            raw = [two_steps((a, -b, 2+c), drive, CONFIG) for a, b in product(places, repeat=2)]
            for (head, step), reference in zip(raw, steps, strict=True):
                if (not isfinite(head) or not isfinite(step)
                        or abs(head-float(x)) > 1e-15 or abs(step-float(reference)) > 1e-15):
                    raise ArithmeticError("native transition does not match direct formula")
            delta = rectangular([step*step for _, step in raw])
            if abs(delta-float(prediction)) > 1e-15:
                raise ArithmeticError("equal-force product identity failed")
            pairs.append(dict(c=c, raw=raw, x=str(x), product=str(prediction), pair=delta))
    return dict(drive=drive, pairs=pairs, third=pairs[1]["pair"]-pairs[0]["pair"])


def in_band(value):
    return -1.1e-9 < value < -1.8e-10


def classify(rows):
    means = [(a["third"]+b["third"])/2 for a, b in zip(rows[:3], rows[3:], strict=True)]
    average = fsum(r["third"] for r in rows)/6
    signs = all(r["third"]*r["drive"][0] > 0. for r in rows)
    if signs and in_band(average) and all(map(in_band, means)):
        outcome = "signed-residual"
    elif abs(average) <= 1e-15:
        outcome = "unresolved-mean"
    else:
        outcome = "prediction-mismatch"
    return dict(outcome=outcome, opposite_means=means, average=average)


def audit(root):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    result = dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                  control=measure((0., 0.)))
    if not in_band(result["control"]["third"]):
        return dict(result, outcome="control-mismatch")
    rows = [measure((first, CYCLE[(i+1) % 6])) for i, first in enumerate(CYCLE)]
    return dict(result, phases=rows, **classify(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
