"""Read the frozen receiver archives to size a possible pulse test; solve no equations."""

import json
from fractions import Fraction
from hashlib import file_digest
from math import pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline


ARCHIVE = Path("reports/dynamics/rotation")
PROFILE = ARCHIVE / "shared_memory_receiver_profile_fixed_grid_2026-12-15"
SCATTER = ARCHIVE / "shared_memory_receiver_scattering_2026-12-15"
HASHES = {
    PROFILE / "summary.json": "bbdb1f59a880187ef8d3cb28478ffa5803e68caddbef050ff10337b969590db9",
    PROFILE / "radial_profile.npz": "aa429982d743734281d04dbe94f346da638a384a2e7366813ab75125b0b49ed2",
    SCATTER / "summary.json": "4a85432cd3f0db47e9ea1935e8aa997bfc78b0f8b7913bed584904dddd6a10d9",
}
RADII = (120., 136.)


def shell_ledger(r, f, f_z, z, kinetic_coefficient, coefficient_z, radius):
    if not r[0] == 0 < radius <= r[-1]:
        raise ValueError("sphere lies outside the archived profile")
    profile = CubicSpline(r, f, extrapolate=False)
    tangent = CubicSpline(r, f_z, extrapolate=False)
    grid = np.append(r[r < radius], radius)
    u, u_z = profile(grid), tangent(grid)
    source = u * (1 + u*u)
    b = kinetic_coefficient
    # Differentiate Q_R along the branch, not in phase space at fixed profile.
    integrand = u*u + (b + 2*z*coefficient_z)*source**2
    integrand += 4*z*(u + b*source*(1 + 3*u*u))*u_z
    q_prime = float(4*pi*simpson(grid*grid*integrand, x=grid))
    boundary = float(4*pi*radius**2*profile(radius, 1)*2*sqrt(z)*tangent(radius))
    charge = float(4*pi*sqrt(z)*simpson(grid*grid*(u*u + b*source**2), x=grid))
    return {"q": charge, "q_prime": q_prime, "dE_minus_omega_dQ": boundary}


def audit(root):
    for path, digest in HASHES.items():
        with (root/path).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError(f"archive content changed: {path}")
    profile = json.loads((root/PROFILE/"summary.json").read_text(encoding="utf-8"))
    scatter = json.loads((root/SCATTER/"summary.json").read_text(encoding="utf-8"))
    z = profile["z"]
    if scatter["z"] != z or profile["outcome"] != "both-negative-slope":
        raise ValueError("the scattering and the profile do not share the qualified core")
    nu = scatter["cases"]["high_memory"]["lab_frequencies"][0]
    records = {}
    with np.load(root/PROFILE/"radial_profile.npz", allow_pickle=False) as data:
        for model, b, b_z in (("memory", (1-z)**-2, 2*(1-z)**-3),
                              ("instant", profile["instant_alpha"], 0.)):
            r, f, f_z = data["radius"], data["u"], data[model+"_f_z"]
            shells = {str(radius): shell_ledger(r, f, f_z, z, b, b_z, radius) for radius in RADII}
            fine = profile["profiles"][model]["fine"]
            total = shell_ledger(r, f, f_z, z, b, b_z, r[-1])
            errors = {name: abs(total[key]/fine[name]-1)
                      for name, key in (("charge", "q"), ("slope", "q_prime"))}
            if max(errors.values()) > 1e-7:
                raise ValueError(f"branch tangent reconstruction disagrees: {model}")
            conversion = scatter["cases"]["high_"+model]["fine"]["outgoing_flux_fractions"][1]
            charge_gain = 2*conversion/nu
            records[model] = {"shells": shells, "relative_profile_errors": errors,
                              "monochromatic_dQ_per_input_energy": charge_gain,
                              "branch_domega_per_input_energy": charge_gain/fine["slope"],
                              "branch_curvature_domega_dQ": 1/fine["slope"]}
    band_charge_mismatch = 1/Fraction(11, 5) - 1/Fraction(9, 4)
    return {"records": records, "high_band_edge_charge_mismatch_per_equal_energy": str(band_charge_mismatch),
            "nu_plus": nu, "outcome": "archive-and-preflight-only"}


if __name__ == "__main__":
    print(json.dumps(audit(Path(__file__).resolve().parents[3]), indent=2, allow_nan=False))
