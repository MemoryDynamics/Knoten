"""Frozen-translation diagnostic for the existing directed-read and balanced pair laws."""

import json
from hashlib import file_digest
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from emergenz_knoten.quasistatic_pair import reciprocal_visible_memory_pair_interaction
from emergenz_knoten.reciprocal_nodes import reciprocal_pair_response
from emergenz_knoten.state import FiniteMemoryState, memory_centroid
from experiments.current.reference.fifo_l3_shared_age_budget import ARCHIVE, BASE, CONFIG, HASHES, HORIZON


def pair_law(radius, scale=1.):
    rep, att = CONFIG.sigma_rep**2, CONFIG.sigma_att**2
    u = CONFIG.amplitude_rep*np.exp(-radius**2/(2*rep))
    v = CONFIG.amplitude_att*np.exp(-radius**2/(2*att))
    return scale*(u-v), scale*radius*(-u/rep+v/att)


def direct_reads(first, second, difference, scale):
    """The difference is x_A-x_B, with both stored shapes fixed relative to their heads."""
    out = []
    for sign, source in ((1, second), (-1, first)):
        delta = sign*difference-(source.memory-source.x)
        lengths = np.linalg.norm(delta, axis=1)
        _, derivative = pair_law(lengths, scale)
        factor = np.divide(derivative, lengths, out=np.zeros_like(lengths), where=lengths != 0.)
        out.append(-((source.weights*factor) @ delta))
    return np.array(out)


def checked_reads(first, second, difference, scale):
    center_separation = -difference+(memory_centroid(second)-second.x)-(memory_centroid(first)-first.x)
    no_noise = np.zeros((1, first.dim))
    result = reciprocal_pair_response(first, second, CONFIG, initial_center_separation=center_separation,
                                      first_noise=no_noise, second_noise=no_noise, sample_steps=[0, 1],
                                      cross_eta=scale)
    if not np.allclose(result.positions[0, 2, 0]-result.positions[0, 2, 1], difference, atol=1e-13, rtol=0.):
        raise ValueError("pair API did not reconstruct the requested head separation")
    reads = result.positions[1, 2]-result.positions[1, 0]
    direct = direct_reads(first, second, difference, scale)
    error = float(np.max(np.abs(reads-direct)))
    if error > 1e-12:
        raise ValueError("existing pair step disagrees with the frozen cross reads")
    balanced = reciprocal_visible_memory_pair_interaction(
        first, second, center_separation,
        radial_pair_energy=lambda r: pair_law(r, scale)[0],
        radial_pair_energy_derivative=lambda r: pair_law(r, scale)[1],
    )
    graded = np.stack((balanced.force_on_first, balanced.force_on_second))
    relative_error = float(np.linalg.norm((reads[0]-reads[1])-(graded[0]-graded[1])))
    if relative_error > 1e-12 or not np.array_equal(graded[0], -graded[1]):
        raise ValueError("balanced reference disagrees with the relative read")
    return {"head_difference": difference.tolist(), "existing_cross_reads": reads.tolist(),
            "existing_cross_sum": reads.sum(axis=0).tolist(), "symmetric_static_reads": graded.tolist(),
            "max_native_read_disagreement": error, "relative_read_difference": relative_error}


def audit(root):
    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("native core is not from the source tree")
    for command in (["diff", "--name-only", BASE, "--", "src"],
                    ["ls-files", "--others", "--exclude-standard", "--", "src"]):
        if check_output(["git", *command], cwd=root).strip():
            raise ValueError("native source differs from the frozen source contract")
    for name, digest in HASHES.items():
        with (root/ARCHIVE/name).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError("fixed L3 archive changed")
    data = json.loads((root/ARCHIVE/"summary.json").read_text(encoding="utf-8"))
    paths = np.load(root/ARCHIVE/"empty_positions.npy", allow_pickle=False)
    end = data["dwell_start"]
    radius = data["radius"]
    weights = core.exponential_memory_weights(CONFIG.alpha, HORIZON, memory_mass=CONFIG.memory_mass)
    pair = [FiniteMemoryState(paths[i, 0, end], paths[i, 0, end-HORIZON+1:end+1][::-1], weights)
            for i in range(2)]
    if data["seeds"][0][0] != 403000 or data["seeds"][1][0] != 607000 or end != 9000:
        raise ValueError("archived fixture does not match the two fixed cells")
    inverted = FiniteMemoryState(-pair[0].x, -pair[0].memory, weights)
    rows = [checked_reads(*pair, radius*np.array([-d, 0.]), CONFIG.eta) for d in (4., 5.)]
    mirror = checked_reads(pair[0], inverted, radius*np.array([-4., 0.]), CONFIG.eta)
    if np.linalg.norm(mirror["existing_cross_sum"]) > 1e-12:
        raise ValueError("centrally inverted control failed to balance")
    read_integrals = radius*(np.array(rows[0]["existing_cross_sum"])-rows[1]["existing_cross_sum"])
    return {"l3_cells": [403000, 607000], "checkpoint": end, "head_reads": rows,
            "centrally_inverted_control": mirror, "rectangle_read_integrals": read_integrals.tolist()}


if __name__ == "__main__":
    print(json.dumps(audit(Path(__file__).resolve().parents[3]), indent=2, allow_nan=False))
