"""One next seam and an event-time sensitivity of the archived carrier reference."""

import argparse
import json
from hashlib import file_digest
from math import cos, pi, sin, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from experiments.current.reference.fifo_clocked_carrier_handoff import (
    A, B, CARRIER, CIRCUMFERENCE, D, U, conserved, contact, transport,
)


ARCHIVE = Path("reports/project/meta/preregistration/fifo_clocked_carrier_handoff_prepared_tail_2026-12-23.json")
DIGEST = "72937dcd383333385fb62a71353ac601adb0bd19316138c9cd33ca751b31dd8f"
DELTA = 1/1024


def archived_before_b(arm, which):
    """Recover the unobserved A coordinate from the exact half-spring phase."""
    a_write, *b_writes = arm["events"]
    row = b_writes[which-1]
    b = row["carrier_in_position"]
    s = arm["sign"]
    q = np.array([b+(-2. if which == 1 else 2.), 0., 0., *row["b_before_q"], b])[:, None]
    p = np.array([row["a_head_momentum_before"], s*D, -s*D,
                  *row["b_before_p"], row["carrier_in_momentum"]])[:, None]
    clocks = np.sqrt(2*np.array([a_write["clock_energy_after"], row["clock_energy_before"]]))
    if not np.allclose(conserved(q, p, clocks), [arm["initial_energy"], arm["initial_momentum"]],
                       atol=1e-12, rtol=0.):
        raise ValueError("could not reconstruct the archived phase state")
    return q, p, clocks, row


def proposed_b_copy(q, p, clocks, time):
    delays = np.array([CIRCUMFERENCE[0]-time*clocks[0], CIRCUMFERENCE[1]])/clocks
    if min(delays) <= 0. or delays[1] >= delays[0]:
        raise ValueError("B is not the next rotor crossing")
    q1, p1 = transport(q, p, delays[1])
    errors = abs(conserved(q1, p1, clocks)-conserved(q, p, clocks))
    return {"b_time": float(time+delays[1]), "a_time": float(time+delays[0]),
            "b_copy_error": float(q1[CARRIER, 0]-q1[B+2, 0]),
            "carrier_arrival_position": float(q1[CARRIER, 0]),
            "required_old_slot_position": float(q1[B+2, 0]),
            "max_flight_ledger_error": float(max(errors))}


def nominal_third(arm):
    q, p, clocks, row = archived_before_b(arm, 2)
    q, p, clocks, gap = contact(q, p, clocks, 1)
    if not np.allclose([gap, .5*clocks[1]**2, p[CARRIER, 0]],
                       [row["write_gap"], row["clock_energy_after"], row["carrier_out_momentum"]],
                       rtol=0., atol=1e-12):
        raise ValueError("second B contact disagrees with archive")
    return proposed_b_copy(q, p, clocks, row["time"])


def detuned_second(arm, delta):
    q, p, clocks, row = archived_before_b(arm, 1)
    p[B+2, 0] += delta
    before = conserved(q, p, clocks)
    q, p, clocks, _ = contact(q, p, clocks, 1)
    if abs(q[B+1, 0]-q[B, 0]) > 1e-12:
        raise ValueError("momentum-only perturbation spoiled the first copy")
    report = proposed_b_copy(q, p, clocks, row["time"])
    return {"tail_offset": delta, **report,
            "max_contact_ledger_error": float(max(abs(conserved(q, p, clocks)-before)))}


def analytic_copy_slope(sign):
    return pi/2 + (1+sign*D)*pi*(1+U-sign*D)/(27/16)


def audit(root):
    with (root/ARCHIVE).open("rb") as handle:
        if file_digest(handle, "sha256").hexdigest() != DIGEST:
            raise ValueError("accepted handoff archive changed")
    past = json.loads((root/ARCHIVE).read_text(encoding="utf-8"))
    if past["outcome"] != "balanced-reference-two-b-writes":
        raise ValueError("reference base is not accepted")
    records = []
    for arm in past["arms"]:
        s = arm["sign"]
        third = nominal_third(arm)
        tau = pi*sqrt(27)/4/sqrt(1.75+s/4)
        predicted = 3*pi/4-2+1.25*tau-cos(tau)-.5*(U-2*s*D)*sin(tau)
        minus, plus = [detuned_second(arm, dp) for dp in (-DELTA, DELTA)]
        numerical = (plus["b_copy_error"]-minus["b_copy_error"])/(2*DELTA)
        error = abs(numerical-analytic_copy_slope(s))
        records.append({"sign": s, "nominal_third": third,
                        "nominal_formula_error": max(abs(third["b_time"]-2*pi-tau),
                                                     abs(third["b_copy_error"]-predicted)),
                        "detuned_second": [minus, plus], "analytic_slope": analytic_copy_slope(s),
                        "numerical_slope": numerical, "slope_error": error})
    valid = all(row["nominal_third"]["b_copy_error"] > 1.
                and row["nominal_formula_error"] <= 1e-12
                and row["nominal_third"]["max_flight_ledger_error"] <= 1e-12
                and row["slope_error"] <= 2e-4
                and row["detuned_second"][0]["b_copy_error"] < -.001
                and row["detuned_second"][1]["b_copy_error"] > .001
                and all(max(pert["max_flight_ledger_error"], pert["max_contact_ledger_error"]) <= 1e-12
                        for pert in row["detuned_second"]) for row in records)
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "detuning": DELTA, "arms": records,
            "outcome": "fixed-return-misses-with-linear-detuning" if valid else "inconclusive"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    with output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")
