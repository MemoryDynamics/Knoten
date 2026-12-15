"""Flux-normalized radial sideband scattering on the frozen receiver profile."""

from __future__ import annotations

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_banded


ARCHIVE = Path("reports/dynamics/rotation/shared_memory_receiver_profile_fixed_grid_2026-12-15")
HASHES = {
    "summary.json": "bbdb1f59a880187ef8d3cb28478ffa5803e68caddbef050ff10337b969590db9",
    "radial_profile.npz": "aa429982d743734281d04dbe94f346da638a384a2e7366813ab75125b0b49ed2",
}
PROBES = {"low": 63/80, "high": 89/40}
LEVELS = ((120., 6000), (136., 12000))
ROT = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)


def potentials(f, z, sigma, model):
    alpha = 1/(1-z)
    mix = 2*np.sqrt(z)*sigma
    f2 = f*f
    pa, pb = 1+3*f2, 1+f2
    a = 2.5+21*f2+40*f2*f2-z
    b = 2.5+7*f2+8*f2*f2-z
    if model == "memory":
        d = 1-z-sigma*sigma
        gap = d*d-mix*mix
        if abs(gap) <= 1e-6:
            raise ValueError("a rotating memory pole is too close")
        p = f*(1+f2)/(1-z)
        a = a - 6*f*p - sigma*sigma - d*pa*pa/gap
        b = b - 2*f*p - sigma*sigma - d*pb*pb/gap
        off = -mix*(1+pa*pb/gap)
    elif model == "instant":
        # The rotating potential Hessian agrees with the full static Schur block.
        a = a - (1+12*f2+15*f2*f2)/(1-z) - sigma*sigma*(1+alpha*pa*pa)
        b = b - (1+4*f2+3*f2*f2)/(1-z) - sigma*sigma*(1+alpha*pb*pb)
        off = -mix*(1+alpha*pa*pb)
    else:
        raise ValueError("unknown reference model")
    matrix = np.stack((a, off, off, b), axis=-1).reshape((*f.shape, 2, 2))
    return ROT.T @ matrix @ ROT


def solve_radial(radius, potentials_, steps, signed_frequencies):
    h = radius/steps
    n = steps+1
    if potentials_.shape != (n, 2, 2) or not np.isfinite(potentials_).all():
        raise ValueError("invalid radial potential")
    diagonal = np.diag(potentials_[-1])
    tail_mix = float(np.max(np.abs(potentials_[-1]-np.diag(diagonal))))
    if tail_mix > 1e-7 or diagonal[0] >= 0 or np.min(np.abs(diagonal)) < 1e-6:
        raise ValueError("boundary channels are not separated or incident wave is closed")
    open_channels = diagonal < 0
    if open_channels[1] and signed_frequencies[1] >= 0:
        raise ValueError("the fixed outgoing convention assumes a negative-frequency open partner")
    k = np.sqrt(np.abs(diagonal))
    decay = np.exp(-h*k*np.where(open_channels, 1j, 1.))
    # Physical complex field amplitudes are y/(sqrt(2) r) in each channel.
    incident = np.sqrt(2/(signed_frequencies[0]*k[0]))
    rhs = np.zeros((n, 2), dtype=complex)
    rhs[-1, 0] = incident*(1-decay[0]**2)

    eye = np.eye(2)
    stencil = eye-h*h*potentials_/12
    main = (-2*eye-5*h*h*potentials_/6).astype(complex)
    upper = np.zeros_like(main)
    lower = np.zeros_like(main)
    lower[1:], upper[:-1] = stencil[:-1], stencil[1:]
    main[0] = main[-1] = eye
    upper[0] = 0
    lower[-1] = -np.diag(decay)
    band = np.zeros((7, 2*n), dtype=complex)
    cells = 2*np.arange(n)
    for i in range(2):
        for j in range(2):
            band[3+i-j, cells+j] = main[:, i, j]
            band[1+i-j, cells[1:]+j] = upper[:-1, i, j]
            band[5+i-j, cells[:-1]+j] = lower[1:, i, j]
    y = solve_banded((3, 3), band, rhs.ravel()).reshape(n, 2)
    residual = np.einsum("nij,nj->ni", main, y)-rhs
    residual[1:] += np.einsum("nij,nj->ni", lower[1:], y[:-1])
    residual[:-1] += np.einsum("nij,nj->ni", upper[:-1], y[1:])
    residual_ratio = float(np.max(np.abs(residual))/max(1, np.max(np.abs(y))))
    if not np.isfinite(y).all() or residual_ratio > 1e-8:
        raise ValueError("radial linear residual control failed")
    outgoing = y[-1].copy()
    outgoing[0] -= incident
    fractions = k*np.abs(outgoing)**2/(k[0]*incident**2)*open_channels
    flux_defect = float(abs(fractions.sum()-1))
    return {"radius": radius, "steps": steps, "open": open_channels.tolist(),
            "k_or_decay": k.tolist(), "incident_energy_per_solid_angle": float(signed_frequencies[0]*k[0]*incident**2/2),
            "outgoing_flux_fractions": fractions.tolist(), "flux_defect": flux_defect,
            "linear_residual": residual_ratio, "boundary_mixing": tail_mix}, y


def audit(root):
    for name, digest in HASHES.items():
        with (root/ARCHIVE/name).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError("frozen receiver archive changed")
    data = json.loads((root/ARCHIVE/"summary.json").read_text(encoding="utf-8"))
    if data["outcome"] != "both-negative-slope":
        raise ValueError("receiver profile did not pass its upstream gate")
    z = data["z"]
    core = np.sqrt(z)
    with np.load(root/ARCHIVE/"radial_profile.npz", allow_pickle=False) as radial:
        interpolant = CubicSpline(radial["radius"], radial["u"], extrapolate=False)
    records, raw = {}, {}
    high = {}
    valid = True
    for key, freq in PROBES.items():
        lab = (freq, 2*core-freq)
        sigma = freq-core
        for model in ("memory", "instant"):
            rows = {}
            name = f"{key}_{model}"
            for label, (radius, steps) in zip(("coarse", "fine", "vacuum"), (*LEVELS, LEVELS[-1]), strict=True):
                grid = np.linspace(0, radius, steps+1)
                f = np.zeros_like(grid) if label == "vacuum" else interpolant(grid)
                pot = potentials(f, z, sigma, model)
                row, y = solve_radial(radius, pot, steps, lab)
                rows[label] = row
                valid &= row["open"] == [True, key == "high"] and row["flux_defect"] <= 5e-5
                if label == "fine":
                    raw[name] = y
                    raw["radius"] = grid
            conversion = rows["fine"]["outgoing_flux_fractions"][1]
            refinement = abs(conversion-rows["coarse"]["outgoing_flux_fractions"][1])
            valid &= refinement <= 5e-5 and rows["vacuum"]["outgoing_flux_fractions"][1] <= 1e-8
            records[name] = {"lab_frequencies": list(lab), "refinement_error": refinement, **rows}
            if key == "high":
                high[model] = conversion
    difference = high["memory"]-high["instant"]
    outcome = "scattering-control-inconclusive"
    if valid:
        outcome = "resolved-model-contrast" if abs(difference) >= .001 else "no-resolved-model-contrast"
    return ({"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
             "numpy": np.__version__, "scipy": scipy.__version__, "archive_hashes": HASHES,
             "z": z, "cases": records, "high_conversion_difference": difference, "outcome": outcome}, raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    output.mkdir(exist_ok=False)
    summary, raw = audit(Path(__file__).resolve().parents[3])
    np.savez(output/"radial_scattering.npz", **raw)
    pending = output/"summary.json.pending"
    with pending.open("x", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2, allow_nan=False)
        handle.write("\n")
    pending.replace(output/"summary.json")


if __name__ == "__main__":
    main()
