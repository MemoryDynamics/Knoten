"""Bounded, autoresearch-inspired engineering pilot; no field simulation."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from secrets import randbits
from subprocess import check_output

import numpy as np
import scipy

from experiments.current.reference import receiver_flux_quadrature as quadrature


DEV_SEED = 52129
AMPLITUDE = 0.25
LATE = 0.85
RETENTION = 0.025
RAW_TOL = 0.0015
EVEN_TOL = 0.012


@dataclass(frozen=True)
class Case:
    time: np.ndarray
    charge: np.ndarray
    outward: np.ndarray
    retained: float


def pulse(time, start, width, n):
    """Independent closed cumulative and density of an equal-integer beta pulse."""
    x = np.clip((time - start) / width, 0, 1)
    degree = 2*n - 1
    cumulative = sum(comb(degree, j) * x**j * (1-x)**(degree-j)
                     for j in range(n, degree+1))
    density = n * comb(degree, n) * x**(n-1) * (1-x)**(n-1) / width
    return np.stack((cumulative, density))


def cases(seed, count):
    rng = np.random.default_rng(seed)
    result = []
    for i in range(count):
        n = int(rng.integers(61, 94))
        t = np.linspace(0, 1, n)
        t[1:-1] += rng.uniform(-0.3, 0.3, n-2) / (n-1)
        retention = (0.0 if i % 2 == 0 else
                     (-1 if i % 4 == 3 else 1) * float(rng.uniform(0.06, 0.12)))
        incoming, out_b, out_vacuum = [
            pulse(t, rng.uniform(lo, hi), rng.uniform(0.14, 0.20), int(rng.integers(3, 6)))
            for lo, hi in ((0.08, 0.13), (0.55, 0.62), (0.44, 0.51))
        ]
        odd = float(rng.uniform(0.08, 0.20))
        signals = []
        for out, gain, base in ((out_b, retention, 1.3), (out_vacuum, 0.0, 0.0)):
            responses = []
            for sign in (-1, 0, 1):
                level = AMPLITUDE * sign
                response = level * odd * (incoming - out)
                response += level**2 * (incoming - (1-gain) * out)
                response[0] += base
                responses.append(response)
            signals.append(responses)
        values = np.asarray(signals)
        result.append(Case(t, values[:, :, 0], -values[:, :, 1], retention))
    return result


def even_excess(values):
    """Even response of B minus sender-only, after removing each zero arm."""
    even = (values[:, 0] + values[:, 2] - 2*values[:, 1]) / (2*AMPLITUDE**2)
    return even[0] - even[1]


def label(values):
    if np.all(values > RETENTION):
        return "positive"
    if np.all(values < -RETENTION):
        return "negative"
    if np.all(np.abs(values) <= RETENTION):
        return "none"
    return "ambiguous"


def score(method, case, outward=None):
    flux = quadrature.integrate(method, case.time, case.outward if outward is None else outward)
    if flux.shape != case.charge.shape or not np.isfinite(flux).all():
        raise ValueError("invalid integral output")
    volume = case.charge - case.charge[..., :1]
    charge = even_excess(volume)
    via_flux = even_excess(-flux)
    late = case.time >= LATE
    expected = label(np.array([case.retained]))
    raw_error = float(np.max(np.abs(volume + flux)))
    even_error = float(np.max(np.abs(charge - via_flux)))
    volume_label, flux_label = label(charge[late]), label(via_flux[late])
    return {"retained": case.retained, "expected": expected, "volume_label": volume_label,
            "flux_label": flux_label, "raw_error": raw_error, "even_error": even_error,
            "pass": raw_error <= RAW_TOL and even_error <= EVEN_TOL and volume_label == flux_label == expected}


def evaluate(method, panel):
    rows = [score(method, case) for case in panel]
    faults = {
        "reversed_face_sign": score(method, panel[0], -panel[0].outward),
        "missing_outflow": score(method, panel[1], np.where(panel[1].time >= 0.43, 0, panel[1].outward)),
    }
    return {"method": method, "cases": rows, "faults": faults,
            "max_even_error": max(row["even_error"] for row in rows),
            "max_raw_error": max(row["raw_error"] for row in rows),
            "eligible": all(row["pass"] for row in rows)
            and all(row["raw_error"] > RAW_TOL and not row["pass"] for row in faults.values())}


def select(results):
    if tuple(r["method"] for r in results) != quadrature.METHODS:
        raise ValueError("the registered candidate sequence changed")
    candidates = [r for r in results if r.get("eligible")]
    if not candidates:
        return None
    winner = min(candidates, key=lambda r: (r["max_even_error"], r["max_raw_error"],
                                            quadrature.METHODS.index(r["method"])))
    return winner["method"]


def fingerprint():
    return {Path(name).name: sha256(Path(name).read_bytes()).hexdigest()
            for name in (__file__, quadrature.__file__)}


def run(development):
    meta = {"head": check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
            "fingerprint": fingerprint(), "numpy": np.__version__, "scipy": scipy.__version__}
    if development is None:
        panel = cases(DEV_SEED, 8)
        results = []
        for method in quadrature.METHODS:
            try:
                results.append(evaluate(method, panel))
            except (ArithmeticError, ValueError) as exc:
                results.append({"method": method, "eligible": False, "technical": str(exc)})
        return {**meta, "stage": "development", "seed": DEV_SEED, "attempts": results,
                "winner": select(results)}
    if (development["stage"] != "development" or development["fingerprint"] != meta["fingerprint"]
            or development["numpy"] != meta["numpy"] or development["scipy"] != meta["scipy"]):
        raise ValueError("frozen development code or numerical environment changed")
    winner = select(development["attempts"])
    if winner is None or development["winner"] != winner:
        raise ValueError("no frozen method is eligible for the holdout")
    seed = randbits(64)
    report = evaluate(winner, cases(seed, 12))
    return {**meta, "stage": "holdout", "seed": seed, "development_head": development["head"],
            "result": report, "outcome": "pilot-pass" if report["eligible"] else "pilot-inconclusive"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--holdout-from", type=Path)
    args = parser.parse_args()
    development = json.loads(args.holdout_from.read_text(encoding="utf-8")) if args.holdout_from else None
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(run(development), handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
