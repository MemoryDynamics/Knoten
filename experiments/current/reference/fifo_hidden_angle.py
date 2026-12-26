"""Certify whole angular response ranges, checking three interior views natively."""

import argparse
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
import json
from math import ceil, floor, isfinite, sqrt
from pathlib import Path
from subprocess import check_output

import mpmath
from mpmath import iv, libmp
import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_matched_drive import Prescribed
from experiments.current.reference.fifo_three_input_readout import BASE, CFG


CONFIG = replace(CFG, dim=3)
SCALE = 10**15
PROBES = (-0.5, 0., 0.5)
ENDPOINTS = "reports/project/meta/preregistration/fifo_hidden_address_2026-12-27.json"


def outward(value):
    a, b = [Q(*libmp.to_rational(v))*SCALE for v in value._mpi_]
    if b-a > Q(1, 100):
        raise ArithmeticError("interval too wide")
    return [floor(a), ceil(b)]


def terms(a, b, c):
    """Coefficients of three exponentials in the hidden cosine."""
    def g(x):
        return iv.exp(-x*x/2)

    def f(x):
        return x*g(x)

    h = g(iv.mpf(1))
    x = (-h*f(a)/4 + h*f(b)/8 - f(iv.mpf(2+c))/16)/16
    p, q = h*g(a)/64, h*g(b)/128
    k = g(p)*g(q)/16
    return [(k*f(x)/4, p*q), (k*f(x-a)*h*iv.exp(-p)/8, (1+p)*q),
            (k*f(x+b)*h*iv.exp(-q)/16, (1+q)*p)]


def curve(parts, t):
    return sum(coef*iv.exp(-rate*t) for coef, rate in parts)


def enclosure(parts):
    left, right = curve(parts, -1), curve(parts, 1)
    slope = (right-left)/2
    curvature = sum(abs(coef)*rate**2*iv.exp(abs(rate)) for coef, rate in parts)
    monotone = bool(abs(slope) > 2*curvature)
    pad = iv.mpf(0) if monotone else curvature/2
    return (left+right)/2, abs(slope), pad, {
        "ends": [outward(left), outward(right)], "curvature": outward(curvature)[1],
        "monotone_certified": monotone, "pad": outward(pad)[1],
    }


def margins(bounds):
    """Componentwise inclusion into the projections of the additive plane."""
    centers, radii, pads = zip(*bounds, strict=True)
    a, b, c, d = centers
    budget = sum(radii)-abs(a-b-c+d)
    return [budget-2*r-e for r, e in zip(radii, pads, strict=True)]


def native(a, b, c, t):
    a, b = float(a.mid), float(b.mid)
    history = np.array([[0., 0., 0.], [a, 1., 0.], [-b, t, sqrt(1-t*t)], [2.+c, 0., 0.]])
    weights = core.exponential_memory_weights(CONFIG.alpha, 4)
    rng = Prescribed((0., 0.))
    x = core.finite_memory_step(history[0], history, weights, CONFIG, rng=rng)
    history, _ = core.update_history(history, x, len(history))
    y = core.finite_memory_step(x, history, weights, CONFIG, rng=rng)
    return float(y[0]-x[0])


def check_value(actual, predicted):
    if not isfinite(actual) or not abs(iv.mpf(actual)-predicted) < iv.mpf(1)/SCALE:
        raise ArithmeticError("visible increment disagrees with angular formula")


def panel(c, previous):
    u = iv.sqrt(2*iv.ln(4)/15)
    cells, bounds = [], []
    for (a, b), old in zip(product((u, 4*u), repeat=2), previous["cells"], strict=True):
        parts = terms(a, b, c)
        center, radius, pad, row = enclosure(parts)
        bounds.append((center, radius, pad))
        for t, branch in zip((-1, 1), old, strict=True):
            if branch["sign"] != t:
                raise ValueError("unexpected endpoint ordering")
            check_value(branch["active"], curve(parts, t))
        row["probes"] = []
        for t in PROBES:
            actual = native(a, b, c, t)
            predicted = curve(parts, t)
            check_value(actual, predicted)
            row["probes"].append([actual, outward(predicted)])
        cells.append(row)
    return dict(c=c, cells=cells, margin_lower=[outward(m)[0] for m in margins(bounds)])


def audit(root):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    old = json.loads((root / ENDPOINTS).read_text(encoding="utf-8"))
    if old["head"] != "70aa2df7e2d5c0d665eda6749428476f9aa75884" or [
        p["c"] for p in old["panels"]
    ] != [0, 1]:
        raise ValueError("unexpected endpoint data")
    panels = [panel(c, p) for c, p in enumerate(old["panels"])]
    passed = all(min(p["margin_lower"]) > 10**7 for p in panels)
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__,
                mpmath=mpmath.__version__, dps=iv.dps, scale=SCALE, cosines=PROBES, panels=panels,
                outcome="additive-ranges" if passed else "inconclusive")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    with parser.parse_args().output.open("x", encoding="utf-8") as handle:
        iv.dps = 50
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
