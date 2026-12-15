"""Exact vacuum comparison for the existing shared-memory receiver controls."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from math import sqrt
from pathlib import Path
from subprocess import check_output


A = Q(5, 2)
OMEGA_SQ = Q(1)
G = Q(1)
C_SQ = Q(1)
Z0 = Q(49, 100)
PROBE = Q(3, 5)


def inverse_full(z, k_sq):
    return A + C_SQ * k_sq - z - G**2 / (OMEGA_SQ - z)


def inverse_local(z, k_sq, inertia):
    return inverse_full(Q(0), k_sq) - inertia * z


def calibrated_inertia():
    return (inverse_full(Q(0), Q(0)) - inverse_full(Z0, Q(0))) / Z0


def audit(root):
    mass = calibrated_inertia()
    gap_full = Q(1, 2)
    if inverse_full(gap_full, Q(0)) != 0:
        raise ValueError("the fixed full vacuum spectral edge changed")
    gap_local = inverse_full(Q(0), Q(0)) / mass
    k_full_sq = -inverse_full(PROBE, Q(0)) / C_SQ
    k_local_sq = -inverse_local(PROBE, Q(0), mass) / C_SQ
    front_ratio_sq = 1 / mass
    flux_ratio_sq = k_full_sq / k_local_sq
    residual_front_match = inverse_full(Z0, Q(0)) - inverse_local(Z0, Q(0), Q(1))
    match = (
        inverse_full(Z0, Q(0)) == inverse_local(Z0, Q(0), mass)
        and inverse_full(Q(0), Q(1)) == inverse_local(Q(0), Q(1), mass)
        and 0 < front_ratio_sq < 1 and residual_front_match < 0
        and Z0 < gap_full < gap_local < PROBE < OMEGA_SQ
        and k_full_sq > k_local_sq > 0 and flux_ratio_sq > 1
    )
    exact = {"profile_matched_inertia": mass, "profile_matched_front_ratio_sq": front_ratio_sq,
             "full_gap_z": gap_full, "profile_matched_gap_z": gap_local,
             "front_matched_inverse_residual_at_z0": residual_front_match,
             "full_k_sq_at_probe": k_full_sq, "profile_matched_k_sq_at_probe": k_local_sq,
             "same_trace_flux_ratio_full_over_profile_matched_sq": flux_ratio_sq}
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "probe_z": str(PROBE), "profile_calibration_z": str(Z0),
            "exact": {key: str(value) for key, value in exact.items()},
            "profile_matched_front_ratio": sqrt(front_ratio_sq),
            "same_trace_flux_ratio_full_over_profile_matched": sqrt(flux_ratio_sq),
            "outcome": "vacuum-calibration-obstruction-pass" if match else "inconclusive"}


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
