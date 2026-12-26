"""Can one common playback reproduce all visible two-point response sets?"""

import argparse
from dataclasses import replace
from decimal import Decimal as D, localcontext
from itertools import product
import json
from math import isfinite
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_matched_drive import Prescribed, rectangular
from experiments.current.reference.fifo_three_input_readout import BASE, CFG


CONFIG = replace(CFG, dim=2)
TOL = 1e-10
SIGNS = (-1, 1)


def support_gap(supports):
    """No common ordering of latent labels is assumed between settings."""
    if len(supports) != 4 or any(len(s) != 2 for s in supports):
        raise ValueError("four binary supports required")
    return min(abs(rectangular(values)) for values in product(*supports))


def direct(a, b, c, sign, playback=None):
    """First position and second visible increment, independently in decimal."""
    def g(x):
        return (-x*x/2).exp()

    def f(x):
        return x*g(x)

    x = (-g(D(1))*f(a)/4 + g(D(1))*f(b)/8 - f(D(2+c))/16)/16
    z = -g(D(1))*(g(a)/4+sign*g(b)/8)/16 if playback is None else playback
    step = (f(x)*g(z)/4 + f(x-a)*g(z-1)/8 + f(x+b)*g(z-sign)/16)/16
    return x, z, step


def record(a, b, c, sign, donor, weights):
    history = np.array([[0., 0.], [float(a), 1.], [-float(b), sign], [2.+c, 0.]])
    rng = Prescribed((0., 0., 0.))
    xy = core.finite_memory_step(history[0], history, weights, CONFIG, rng=rng)
    history, _ = core.update_history(history, xy, len(history))
    active = core.finite_memory_step(xy, history, weights, CONFIG, rng=rng)[0]-xy[0]
    reference = direct(a, b, c, sign)
    if donor is None:
        donor = float(xy[1]), reference[1]
    # One intervention: replace the new hidden coordinate in head and newest slot.
    history[0, 1] = donor[0]
    replay = core.finite_memory_step(history[0], history, weights, CONFIG, rng=rng)[0]-xy[0]
    expected_replay = direct(a, b, c, sign, playback=donor[1])[2]
    values = tuple(map(float, (*xy, active, replay)))
    expected = (*reference, expected_replay)
    if any(not isfinite(y) or abs(y-float(e)) > 1e-15
           for y, e in zip(values, expected, strict=True)):
        raise ArithmeticError("native result does not match the direct computation")
    return dict(sign=sign, x=values[0], z=values[1], active=values[2], replay=values[3],
                decimal=[str(y) for y in expected]), donor


def panel(c):
    weights = core.exponential_memory_weights(CONFIG.alpha, core.memory_horizon(CONFIG))
    with localcontext() as ctx:
        ctx.prec = 60
        u = (2*D(4).ln()/15).sqrt()
        donors = {}
        cells = []
        for a, b in product((u, 4*u), repeat=2):
            branches = []
            for sign in SIGNS:
                row, donors[sign] = record(a, b, c, sign, donors.get(sign), weights)
                branches.append(row)
            cells.append(branches)
    first = [row["x"] for cell in cells for row in cell]
    if max(first)-min(first) > 1e-15:
        raise ArithmeticError("first visible positions are not matched")
    playback = [rectangular([cell[j]["replay"] for cell in cells]) for j in (0, 1)]
    if max(map(abs, playback)) > 1e-15:
        raise ArithmeticError("common playback is not additive")
    supports = [[row["active"] for row in cell] for cell in cells]
    gap = support_gap(supports)
    split = min(abs(y-x) for x, y in supports)
    return dict(c=c, cells=cells, playback=playback, gap=gap, split=split,
                separated=gap > 4*TOL and split > 2*TOL)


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
                  tolerance=TOL, panels=[panel(0), panel(1)])
    result["outcome"] = ("nonadditive-support" if all(p["separated"] for p in result["panels"])
                         else "inconclusive")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
