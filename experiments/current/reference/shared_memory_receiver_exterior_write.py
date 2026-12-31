"""Finite exterior preparation of a visible-state cancellation in the linear vacuum."""

import argparse
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.fft import dst
from scipy.integrate import simpson


LENGTH, START, PROBE = 2048., 1024., .5
RECEIVER, INNER_END, OUTER_START, OUTER_END = 6., 12., 768., 896.
INTERVALS = (8192, 16384)


def spectrum(k, intervals, time):
    # From the signed incident branches, with the same spatial envelope.
    d = 2.5+k*k
    split = np.sqrt((d-1)**2+4)
    minus, plus = np.sqrt((d+1-split)/2), np.sqrt((d+1+split)/2)
    envelope = np.where((k > .5) & (k < 1.5), np.sin(np.pi*(k-.5))**8, 0.)
    envelope *= (np.pi/LENGTH)*np.sqrt(intervals/2)
    modal = envelope/(1-minus**2), -envelope/(1-plus**2)
    cos_lo, cos_hi = np.cos(minus*time), np.cos(plus*time)
    vel_lo, vel_hi = -minus*np.sin(minus*time), -plus*np.sin(plus*time)
    return np.array([envelope*(cos_lo-cos_hi), modal[0]*cos_lo+modal[1]*cos_hi,
                     envelope*(vel_lo-vel_hi), modal[0]*vel_lo+modal[1]*vel_hi])


def advance(k, state, time):
    # Diagonalize the original coupled operator, independently of the input recipe.
    operator = np.broadcast_to(np.array([[0., -1.], [-1., 1.]]), (k.size, 2, 2)).copy()
    operator[:, 0, 0] = 2.5+k*k
    eigenvalues, basis = np.linalg.eigh(operator)
    freq = np.sqrt(eigenvalues)
    q, v = (np.einsum("nji,jn->ni", basis, item) for item in (state[:2], state[2:]))
    cos, sin = np.cos(freq*time), np.sin(freq*time)
    q_next, v_next = q*cos+v*sin/freq, v*cos-q*freq*sin
    return np.vstack([np.einsum("nij,nj->in", basis, item) for item in (q_next, v_next)])


def smooth_step(x):
    x = np.clip(x, 0., 1.)
    return x**3*(10-15*x+6*x*x)


def energy_norm(k, state, spacing):
    u, m, ut, mt = state
    return float(np.sqrt(spacing*np.sum((k*k+1.5)*u*u+(m-u)**2+ut*ut+mt*mt)))


def compare(intervals):
    h = LENGTH/intervals
    r = h*np.arange(1, intervals)
    k = (np.pi/LENGTH)*np.arange(1, intervals)
    chi = smooth_step((r-RECEIVER)/(INNER_END-RECEIVER))
    chi *= smooth_step((OUTER_END-r)/(OUTER_END-OUTER_START))
    inside = r <= RECEIVER

    def transform(y):
        return dst(y, type=1, norm="ortho", axis=-1)

    incoming = spectrum(k, intervals, -START)
    incoming_r = transform(incoming)
    exterior_r = chi*incoming_r
    exterior = transform(exterior_r)
    norm = energy_norm(k, incoming, h)
    error = energy_norm(k, exterior-incoming, h)/norm
    state = advance(k, exterior, START)
    expected = spectrum(k, intervals, 0.)
    at_probe = advance(k, state, PROBE)

    def local(field, radius):
        # The radial field r*u (or r*m) is zero at the origin.
        samples = np.r_[0., field[r <= radius]]
        return float(np.sqrt(simpson(samples**2, dx=h))/norm)

    return {
        "spacing": h,
        "initial_receiver_peak": float(np.max(np.abs(exterior_r[:, inside]))),
        "removed_relative_energy_norm": error,
        "switch_relative_energy_error": energy_norm(k, state-expected, h)/norm,
        "relative_energy_norm_defect": abs(energy_norm(k, state, h)-energy_norm(k, exterior, h))/norm,
        "global_visible_switch_norm": float(np.sqrt(h*np.sum((1+k*k)*state[0]**2+state[2]**2))/norm),
        "local_switch_memory": local(transform(state[1]), RECEIVER),
        "local_probe_visible": local(transform(at_probe[0]), 5.),
    }


def audit():
    coarse, fine = map(compare, INTERVALS)
    def passes(row):
        return (row["initial_receiver_peak"] == 0.
                and row["removed_relative_energy_norm"] <= 1e-5
                and row["switch_relative_energy_error"] <= 1e-5
                and row["relative_energy_norm_defect"] <= 1e-11
                and row["global_visible_switch_norm"] <= 1e-5
                and row["local_switch_memory"] >= .1
                and row["local_probe_visible"] >= .03)

    refinement = max(abs(fine[key]-coarse[key])
                     for key in ("local_switch_memory", "local_probe_visible"))
    success = passes(coarse) and passes(fine) and refinement <= 2e-4
    return {"head": check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
            "numpy": np.__version__, "scipy": scipy.__version__,
            "coarse": coarse, "fine": fine, "local_refinement_error": refinement,
            "outcome": "vacuum-exterior-write-pass" if success else "inconclusive"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(audit(), handle, indent=2, allow_nan=False)
        handle.write("\n")
