"""Check the phase-offset moment rule on a fixed gyroscopic control."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.integrate import solve_ivp


H = (0, 0, 0, 1, -3, 3, -1)  # t^3 (1 - t)^3 on [0, 1]
TIMES = (0.25, 0.5, 0.75, 1, 1.5, 2, 3)


def differentiate(poly):
    return tuple(i * coefficient for i, coefficient in enumerate(poly) if i)


def moment(poly, order=0):
    return sum(Q(coefficient, i + order + 1) for i, coefficient in enumerate(poly))


def forcing(poly, t):
    return float(np.polynomial.polynomial.polyval(t, poly)) if 0 < t < 1 else 0.0


def integrate(a_poly, b_poly):
    def rhs(t, state):
        a, b, da, db = state
        return (da, db, 2*a + 2*db + forcing(a_poly, t), -2*da + forcing(b_poly, t))

    result = solve_ivp(rhs, (0, TIMES[-1]), np.zeros(4), t_eval=TIMES,
                       method="DOP853", max_step=0.025, rtol=2e-12, atol=2e-14)
    if not result.success or result.y.shape != (4, len(TIMES)) or not np.isfinite(result.y).all():
        raise ValueError("the fixed response comparison did not finish")
    return result.y.T


def audit(root):
    first = differentiate(H)
    second = differentiate(first)
    cases = {"double_null": second, "first_moment_control": first}
    rows = {}
    for label, b_poly in cases.items():
        orbit = integrate(second, b_poly)
        records = []
        for t, (a, b, da, db) in zip(TIMES, orbit, strict=True):
            records.append({"time": t, "a": float(a), "b": float(b), "da": float(da), "db": float(db),
                            "charge_change": float(2*a + db), "phase_moment": float(da - b)})
        rows[label] = {"moment_a0": str(moment(second)), "moment_b0": str(moment(b_poly)),
                       "moment_b1": str(moment(b_poly, 1)), "late_phase_moment_exact": str(moment(second) - moment(b_poly, 1)),
                       "records": records}

    good = True
    for label in cases:
        data = rows[label]
        theta = float(Q(data["late_phase_moment_exact"]))
        good &= max(abs(row["a"]) for row in data["records"]) > 1e-4
        for row in data["records"]:
            if row["time"] >= 1:
                good &= abs(row["charge_change"]) <= 1e-10 and abs(row["phase_moment"] - theta) <= 1e-10
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "controls": rows, "outcome": "phase-moment-null-pass" if good else "inconclusive"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    result = audit(Path(__file__).resolve().parents[3])
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
