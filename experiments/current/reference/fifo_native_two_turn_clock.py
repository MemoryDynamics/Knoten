"""Frozen-path native drift certificate for one alternating two-turn clock."""

import argparse
import json
from hashlib import file_digest
from math import ceil, pi, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np
from scipy.special import log_ndtr

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_shared_age_budget import ARCHIVE, BASE, CONFIG, HASHES, HORIZON


class ZeroInnovation:
    def normal(self, size):
        return np.zeros(size)


def periodic_skeleton(radius, theta, sign_a, sign_b):
    loop = round(2*pi/abs(theta))
    chord = 2*radius*np.sin(pi/loop)
    travel = ceil(2*radius/chord)
    phase = 2*pi*np.arange(loop)/loop
    port_to_port = -radius+2*radius*np.arange(travel)/travel
    zeros = np.zeros(travel)
    orbit_a = radius*np.stack((-2+np.cos(phase), sign_a*np.sin(phase)), axis=-1)
    orbit_b = radius*np.stack((2-np.cos(phase), -sign_b*np.sin(phase)), axis=-1)
    schedule = np.concatenate((orbit_a, np.stack((port_to_port, zeros), axis=-1),
                               orbit_b, np.stack((-port_to_port, zeros), axis=-1)))
    return schedule, loop, travel, chord


def native_drift(history, weights):
    x = history[0]
    return core.finite_memory_step(x, history, weights, CONFIG, rng=ZeroInnovation())-x


def direct_drift(history, weights):
    offsets = history[0]-history
    r2 = np.sum(offsets**2, axis=1)
    rep, att = CONFIG.sigma_rep**2, CONFIG.sigma_att**2
    factor = -(CONFIG.amplitude_rep/rep)*np.exp(-r2/(2*rep))
    factor += (CONFIG.amplitude_att/att)*np.exp(-r2/(2*att))
    return -CONFIG.eta*((weights*factor) @ offsets)


def gaussian_hessian_bound(low, high, width, amplitude):
    a, b = (low/width)**2, (high/width)**2
    ea, eb = np.exp(-a/2), np.exp(-b/2)
    radial = np.maximum(np.abs(a-1)*ea, np.abs(b-1)*eb)
    radial = np.maximum(radial, np.where((a <= 3.) & (b >= 3.), 2*np.exp(-1.5), 0.))
    return abs(amplitude)/width**2*np.maximum(ea, radial)


def drift_tube_bound(history, weights, rho):
    distances = np.linalg.norm(history[1:]-history[0], axis=1)
    lo, hi = np.maximum(0., distances-2*rho), distances+2*rho
    hessian = (gaussian_hessian_bound(lo, hi, CONFIG.sigma_rep, CONFIG.amplitude_rep)
               +gaussian_hessian_bound(lo, hi, CONFIG.sigma_att, CONFIG.amplitude_att))
    return 2*rho*abs(CONFIG.eta)*(weights[1:] @ hessian)


def block_bound(position, history_at, start, end, rho, epsilon, weights):
    drift = np.zeros(2)
    max_error = 0.
    allowance = 2*rho
    for step in range(start, end):
        hist = history_at(step)
        value = native_drift(hist, weights)
        drift += value
        allowance += drift_tube_bound(hist, weights, rho)
        max_error = max(max_error, np.linalg.norm(direct_drift(hist, weights)-value))
    displacement = position(end)-position(start)
    residual = float(np.linalg.norm(displacement-drift))
    m = end-start
    standardized = (residual-allowance)/(epsilon*sqrt(m))
    return {"start": start, "end": end, "displacement": displacement.tolist(), "native_drift": drift.tolist(),
            "frozen_residual": residual, "tube_allowance": float(allowance),
            "necessary_noise_sd": float(max(0., standardized)),
            "log10_tube_probability_upper": (float(log_ndtr(-standardized)/np.log(10)) if standardized > 0 else 0.),
            "max_native_read_disagreement": float(max_error)}


def audit(root):
    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("native core is not from the source tree")
    for command in (["diff", "--name-only", BASE, "--", "src"],
                    ["ls-files", "--others", "--exclude-standard", "--", "src"]):
        if check_output(["git", *command], cwd=root).strip():
            raise ValueError("native source differs from the frozen source contract")
    with (root/ARCHIVE/"summary.json").open("rb") as handle:
        if file_digest(handle, "sha256").hexdigest() != HASHES["summary.json"]:
            raise ValueError("locked one-carrier parameter archive changed")
    data = json.loads((root/ARCHIVE/"summary.json").read_text(encoding="utf-8"))
    if data["horizon"] != HORIZON or core.memory_horizon(CONFIG) != HORIZON:
        raise ValueError("frozen horizon mismatch")
    radius, theta, epsilon = data["radius"], data["theta"], data["epsilon"]
    weights = core.exponential_memory_weights(CONFIG.alpha, HORIZON, memory_mass=CONFIG.memory_mass)
    ages = np.arange(HORIZON)
    rows = []
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        p, loop, travel, rho = periodic_skeleton(radius, theta, a, b)
        period = len(p)
        if period >= HORIZON:
            raise ValueError("the proposed clock does not fit once in memory")

        def period_at(n):
            return p[n % period]

        def period_history(n):
            return p[(n-ages) % period]

        start, end = loop//4, loop//2
        rows.append({"signs": [a, b], "inner_arc_a": block_bound(period_at, period_history, start, end, rho, epsilon, weights),
                     "inner_arc_b": block_bound(period_at, period_history, loop+travel+start, loop+travel+end, rho, epsilon, weights)})

    def single_circle(n):
        return radius*np.stack((np.cos(theta*n), np.sin(theta*n)), axis=-1)

    single = block_bound(single_circle, lambda n: single_circle(n-ages), start, end, rho, epsilon, weights)
    all_blocks = [single]+[case[key] for case in rows for key in ("inner_arc_a", "inner_arc_b")]
    valid = (single["frozen_residual"] <= 1e-6
             and max(row["max_native_read_disagreement"] for row in all_blocks) <= 1e-12)
    rejected = valid and all(max(row[k]["necessary_noise_sd"] for k in ("inner_arc_a", "inner_arc_b")) >= 8. for row in rows)
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "loop_writes": loop, "transfer_writes": travel, "period": period, "horizon": HORIZON,
            "noise_std": epsilon, "tube_radius": float(rho), "single_circle": single, "cases": rows,
            "outcome": "fixed-clock-tube-excluded-at-eight-sigma" if rejected else "inconclusive"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    result = audit(Path(__file__).resolve().parents[3])
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")
