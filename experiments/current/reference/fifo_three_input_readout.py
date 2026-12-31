"""Fixed eight-corner comparison for the squared displacement, no parameter scan."""

import argparse
from decimal import Decimal as D, localcontext
from itertools import product
import json
from math import fsum, isfinite
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core


BASE = "9ce9dbf6f387a34b7251ebe984fcaa89bf33b3ef"
CFG = core.SimulationConfig(
    steps=2, dim=1, epsilon=0., eta=1/16, alpha=0.5, max_memory=4, amplitude_att=0.
)


def formula(a, b, c):
    """Direct 60-digit values, independent of the native gradient and FIFO indexing."""
    def force(x):
        return x * (-x*x/2).exp()

    p, q, r = D(1+a), D(3+b), D(1+c)
    x = (-force(p)/4 + force(q)/8 + force(r)/16)/16
    step = (force(x)/4 + force(x-p)/8 + force(x+q)/16)/16
    frozen = (-force(p)/8 + force(q)/16)/16
    return x*x, step*step, frozen*frozen


def native(a, b, c):
    history = np.array([[0.], [1.+a], [-3.-b], [-1.-c]])
    weights = core.exponential_memory_weights(CFG.alpha, core.memory_horizon(CFG))
    rng = np.random.default_rng(42)
    x = core.finite_memory_step(history[0], history, weights, CFG, rng=rng)
    history, _ = core.update_history(history, x, len(history))
    y = core.finite_memory_step(x, history, weights, CFG, rng=rng)
    return float(x[0]**2), float((y[0]-x[0])**2)


def audit(root):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    corners = list(product((0, 1), repeat=3))
    with localcontext() as ctx:
        ctx.prec = 60
        references = [formula(*bits) for bits in corners]
        # (111-110) - (101-100) - (011-010) + (001-000)
        direct = []
        for column in zip(*references, strict=True):
            v = [column[i+1]-column[i] for i in range(0, 8, 2)]
            direct.append((v[3]-v[2])-(v[1]-v[0]))
    if abs(direct[0]) > D("1e-50") or direct[2] != 0:
        raise ArithmeticError("reference null failed")
    rows = []
    for bits, expected in zip(corners, references, strict=True):
        values = native(*bits)
        if any(not isfinite(y) or abs(y-float(e)) > 1e-16
               for y, e in zip(values, expected[:2], strict=True)):
            raise ArithmeticError("native corner disagrees with formula")
        rows.append(dict(bits=bits, native=values, reference=[str(z) for z in expected]))
    delta = [fsum((-1)**(3-sum(r["bits"]))*r["native"][i] for r in rows) for i in (0, 1)]
    pair = fsum((-1)**sum(r["bits"])*r["native"][0] for r in rows if r["bits"][2] == 0)
    if abs(delta[0]) > 1e-15 or abs(delta[1]-float(direct[1])) > 1e-15 or abs(pair) < 1e-8:
        raise ArithmeticError("control or mixed difference failed")
    outcome = "inconclusive"
    if delta[1] < -1e-10:
        outcome = "negative-third-difference"
    elif delta[1] > 1e-10:
        outcome = "opposite-third-difference"
    elif abs(delta[1]) <= 1e-15:
        outcome = "no-resolved-contrast"
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, rows=rows,
                native_deltas=delta, reference_deltas=[str(z) for z in direct],
                first_pair=pair, outcome=outcome)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
