"""One balanced A-to-B handoff using two existing ideal write interfaces."""

import argparse
import json
from math import pi, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np

from experiments.current.reference.fifo_carrier_clock_cycle import CarrierClock
from experiments.current.reference.fifo_reversible_carrier import BoundaryState, write_boundary


A, B, CARRIER = 0, 3, 6
STRIP = ((0, 1, 2, 6), (3, 4, 5, 6))
FLIGHT = CarrierClock(spring=.5)
CIRCUMFERENCE = np.array([32., pi*sqrt(27)/4])
D, U = .25, .5


def preparation(sign, b_tail):
    q = np.array([0., 0., -2., 1., 9*pi/4-2, pi, -2.])[:, None]
    p = np.array([1., -sign*D, 1., 1+U, 0., b_tail, sign*D])[:, None]
    return q, p, np.array([2., 1.]), np.array([0., pi])


def internal_energy(q, p):
    return float(FLIGHT.internal_energy(q[list(STRIP[0])], p[list(STRIP[0])])+p[B, 0]**2/2)


def conserved(q, p, clocks):
    return np.array([internal_energy(q, p)+.5*(clocks @ clocks), np.sum(p)])


def transport(q, p, dt):
    q, p = q.copy(), p.copy()
    ids = list(STRIP[0])
    q[ids], p[ids] = FLIGHT.flight(q[ids], p[ids], dt)
    q[B] += p[B]*dt
    return q, p


def contact(q, p, clocks, site):
    ids = list(STRIP[site])

    def energy_in_chart(local_q, local_p):
        candidate_q, candidate_p = q.copy(), p.copy()
        candidate_q[ids], candidate_p[ids] = local_q, local_p
        return internal_energy(candidate_q, candidate_p)

    result = write_boundary(BoundaryState(q[ids], p[ids], clocks[site]), energy_in_chart)
    if not result.crossed:
        raise ValueError("a clock reflected; the prepared handoff did not transmit")
    next_q, next_p, next_clocks = q.copy(), p.copy(), clocks.copy()
    next_q[ids], next_p[ids] = result.state.position, result.state.momentum
    next_clocks[site] = result.state.clock_momentum
    return next_q, next_p, next_clocks, result.energy_gap


def run_arm(sign, b_tail):
    q, p, clocks, distance = preparation(sign, b_tail)
    initial = conserved(q, p, clocks)
    time, worst = 0., np.zeros(2)
    rows = []
    for wanted in (0, 1, 1):
        delays = distance/clocks
        site = int(np.argmin(delays))
        if site != wanted or abs(delays[0]-delays[1]) <= 1e-10:
            raise ValueError("rotor geometry did not produce the registered order")
        dt = float(delays[site])
        q, p = transport(q, p, dt)
        worst = np.maximum(worst, np.abs(conserved(q, p, clocks)-initial))
        time += dt
        distance -= dt*clocks
        distance[site] = CIRCUMFERENCE[site]
        head, newest, oldest, carrier = STRIP[site]
        entry = {"time": time, "site": "AB"[site], "head_before": float(q[head, 0]),
                 "carrier_in_position": float(q[carrier, 0]), "carrier_in_momentum": float(p[carrier, 0]),
                 "old_slot_position": float(q[oldest, 0]), "old_slot_momentum": float(p[oldest, 0]),
                 "b_before_q": q[B:B+3, 0].tolist(), "b_before_p": p[B:B+3, 0].tolist(),
                 "a_head_momentum_before": float(p[A, 0]), "clock_energy_before": float(.5*clocks[site]**2)}
        q, p, clocks, gap = contact(q, p, clocks, site)
        worst = np.maximum(worst, np.abs(conserved(q, p, clocks)-initial))
        rows.append({**entry, "write_gap": float(gap), "head_after_momentum": float(p[head, 0]),
                     "clock_energy_after": float(.5*clocks[site]**2),
                     "copy_error": float(q[newest, 0]-q[head, 0]),
                     "carrier_out_position": float(q[carrier, 0]), "carrier_out_momentum": float(p[carrier, 0]),
                     "b_after_positions": q[B+1:B+3, 0].tolist()})
    return {"sign": sign, "initial_energy": float(initial[0]), "initial_momentum": float(initial[1]),
            "max_energy_error": float(worst[0]), "max_momentum_error": float(worst[1]),
            "events": rows, "b_internal_separation": float(q[B+1, 0]-q[B+2, 0]),
            "feedback_on_a_relative_to_free_return": float(rows[2]["a_head_momentum_before"]-(1-sign*D))}


def valid_arm(arm):
    rows = arm["events"]

    def near(x, y):
        return np.allclose(x, y, atol=1e-12, rtol=0.)

    s = arm["sign"]
    return (near([row["time"] for row in rows], [0., pi, 2*pi])
            and near([row["write_gap"] for row in rows], [17/32, -11/32, -s/8-1/32])
            and arm["max_energy_error"] <= 1e-12 and arm["max_momentum_error"] <= 1e-12
            and all(abs(row["copy_error"]) <= 1e-12 for row in rows)
            and all(near(row["old_slot_position"], row["carrier_out_position"])
                    and near(row["old_slot_momentum"]+row["carrier_in_momentum"], row["carrier_out_momentum"])
                    and near(row["clock_energy_before"]-row["clock_energy_after"], row["write_gap"]) for row in rows)
            and near(rows[2]["b_after_positions"], [rows[2]["head_before"], rows[1]["head_before"]])
            and near(arm["b_internal_separation"], (U+s*D)*pi)
            and near(arm["feedback_on_a_relative_to_free_return"], U))


def audit(root, *, prepared_tail):
    b_tail = U if prepared_tail else 0.
    plus, minus = run_arm(1, b_tail), run_arm(-1, b_tail)
    incoming_plus, incoming_minus = plus["events"][1], minus["events"][1]
    b_match = max([abs(x-y) for key in ("b_before_q", "b_before_p")
                   for x, y in zip(incoming_plus[key], incoming_minus[key], strict=True)]
                  +[abs(incoming_plus[key]-incoming_minus[key]) for key in ("time", "clock_energy_before")])
    difference = plus["b_internal_separation"]-minus["b_internal_separation"]
    valid = (valid_arm(plus) and valid_arm(minus) and b_match <= 1e-12
             and abs(plus["initial_energy"]-minus["initial_energy"]) <= 1e-12
             and abs(plus["initial_momentum"]-minus["initial_momentum"]) <= 1e-12
             and abs(plus["initial_energy"]-165/32) <= 1e-12
             and abs(plus["initial_momentum"]-(7/2+b_tail)) <= 1e-12
             and abs(difference-pi/2) <= 1e-12)
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "prepared_b_oldest_momentum": b_tail,
            "b_prearrival_match_error": b_match, "b_internal_separation_difference": difference,
            "arms": [plus, minus], "outcome": "balanced-reference-two-b-writes" if valid else "inconclusive"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--prepared-tail", action="store_true", required=True,
                        help="use the corrected, uniquely synchronized B-tail preparation")
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    records = audit(Path(__file__).resolve().parents[3], prepared_tail=args.prepared_tail)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2, allow_nan=False)
        handle.write("\n")
