"""Reconstruct the archived fluxes without importing the radial solver."""

import argparse
import json
from pathlib import Path

import numpy as np


def boundary_flux(samples, spacing, k_squared, incident_frequency):
    samples = np.asarray(samples)
    k_squared = np.asarray(k_squared)
    if samples.shape != (2, 2) or not np.isfinite(samples).all():
        raise ValueError("expected two finite radial samples in both channels")
    if (k_squared.shape != (2,) or not np.isfinite(k_squared).all()
            or k_squared[0] <= 0 or np.any(k_squared == 0) or spacing <= 0
            or incident_frequency <= 0):
        raise ValueError("invalid far-field dispersion")
    propagates = k_squared > 0
    k = np.sqrt(np.abs(k_squared))
    phase = np.exp(1j * spacing * k[propagates])
    det = phase - phase.conjugate()
    if np.min(np.abs(det)) < 1e-8:
        raise ValueError("incoming and outgoing samples cannot be separated")
    prev, end = samples
    incoming = (end[propagates] * phase - prev[propagates]) / det
    outgoing = end[propagates] - incoming
    incoming_flux = k[0] * abs(incoming[0])**2
    if incoming_flux <= 1e-20:
        raise ValueError("incident wave absent")
    fractions = np.zeros(2)
    fractions[propagates] = k[propagates] * np.abs(outgoing)**2 / incoming_flux
    closed_defect = (end[1] - np.exp(-spacing * k[1]) * prev[1]
                     if not propagates[1] else 0.)
    return {"energy": float(incident_frequency * incoming_flux / 2),
            "fractions": fractions.tolist(),
            "flux_defect": float(abs(fractions.sum() - 1)),
            "partner_incoming_ratio": float(abs(incoming[1] / incoming[0])) if propagates[1] else 0.,
            "closed_defect": float(abs(closed_defect / incoming[0]))}


def audit(output):
    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    z = summary["z"]
    records = {}
    with np.load(output / "radial_scattering.npz", allow_pickle=False) as archive:
        r = archive["radius"]
        if r.shape != (12001,) or not np.isfinite(r).all() or r[0] != 0 or r[-1] != 136:
            raise ValueError("unexpected archive grid")
        spacing = (r[-1] - r[0]) / (len(r) - 1)
        if np.max(np.abs(np.diff(r) - spacing)) > 1e-12:
            raise ValueError("radial samples are not on the registered uniform grid")
        for label, probe in (("low", 63/80), ("high", 89/40)):
            frequencies = np.array([probe, 2*np.sqrt(z)-probe])
            w = frequencies**2
            for model, k2 in (("memory", w + 1/(1-w) - 2.5),
                              ("instant", (1+1/(1-z))*w - 1.5)):
                name = f"{label}_{model}"
                y = archive[name]
                if y.shape != (len(r), 2) or not np.isfinite(y).all():
                    raise ValueError(f"invalid radial solution: {name}")
                saved = summary["cases"][name]["fine"]
                reconstructed = boundary_flux(y[-2:], spacing, k2, probe)
                delta = float(np.max(np.abs(np.array(reconstructed["fractions"])
                                             - saved["outgoing_flux_fractions"])))
                if (abs(reconstructed["energy"] - 1) > 1e-10 or delta > 1e-10
                        or reconstructed["partner_incoming_ratio"] > 1e-10
                        or reconstructed["closed_defect"] > 1e-10):
                    raise ValueError(f"independent boundary readout disagrees: {name}")
                records[name] = {**reconstructed, "max_fraction_difference": delta}
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    print(json.dumps(audit(parser.parse_args().output), indent=2, allow_nan=False))
