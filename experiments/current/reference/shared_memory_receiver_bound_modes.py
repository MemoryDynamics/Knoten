"""Count and resolve radial modes in a fixed inset of the common far-field gap."""

import argparse
import json
from hashlib import file_digest
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import eigsh

from experiments.current.reference.shared_memory_receiver_core_write import (
    ARCHIVE, HASHES, core_profile, terminal_template,
)
from experiments.current.reference.shared_memory_receiver_scattering import ROT, potentials


BAND = (.325, 1.)
GRIDS = ((144., .25), (168., .125))


def inertia(onsite, h):
    link_sq = h**-4
    correction_a = correction_b = correction_c = 0.
    count = 0
    for cell in onsite.tolist():
        a = cell[0][0]+2/h**2-correction_a
        b = cell[0][1]-correction_b
        c = cell[1][1]+2/h**2-correction_c
        det = a*c-b*b
        if abs(det) < 1e-15*max(abs(a), abs(b), abs(c))**2 or det == 0. or not np.isfinite(det):
            raise ValueError("unresolved block inertia pivot")
        count += 1 if det < 0 else (2 if a+c < 0 else 0)
        correction_a, correction_b, correction_c = (link_sq*c/det, -link_sq*b/det, link_sq*a/det)
    return count


def brackets(count_at, lo, hi):
    nlo, nhi = count_at(lo), count_at(hi)
    if not 0 <= nhi-nlo <= 64:
        raise ValueError("endpoint mode count outside the registered budget")
    todo = [(lo, nlo, hi, nhi)]
    result = []
    while todo:
        a, nl, b, nr = todo.pop()
        if nl == nr:
            continue
        if b-a <= 4e-11:
            if nr != nl+1:
                raise ValueError("unresolved multiple crossing")
            result.append((a, b))
            continue
        mid = (a+b)/2
        nm = count_at(mid)
        if not nl <= nm <= nr:
            raise ValueError("inertia count is not increasing in the selected bracket")
        todo.extend(((mid, nm, b, nr), (a, nl, mid, nm)))
    return [nlo, nhi], result


def radial_matrix(onsite, h):
    n = len(onsite)
    cells = 2*np.arange(n)
    spatial = diags((-1., 2., -1.), (-1, 0, 1), shape=(n, n))/h**2
    rows = (cells[:, None, None]+np.array([0, 1])[None, :, None])*np.ones((1, 1, 2), dtype=int)
    columns = rows.transpose(0, 2, 1)
    local = coo_matrix((onsite.ravel(), (rows.ravel(), columns.ravel())), shape=(2*n, 2*n))
    return (kron(spatial, eye(2))+local).tocsc()


def mode_metrics(r, f, omega, sigma, field, template):
    h = r[0]
    f2 = f*f
    z = omega*omega
    p = f*(1+f2)/(1-z)
    coupling = np.stack((1+3*f2, 1+f2), axis=-1)
    gap_diag = 1-(omega+sigma*np.array([1., -1.]))**2
    memory = (((field*coupling) @ ROT)/gap_diag) @ ROT.T
    pair = np.stack((field, memory), axis=1)

    def norm(a):
        return float(np.sqrt(h*np.sum(a*a)))

    padded = np.pad(field, ((1, 1), (0, 0)))
    curvature = (padded[:-2]-2*field+padded[2:])/h**2
    diagonal = np.stack((2.5+21*f2+40*f2*f2-6*f*p-z,
                         2.5+7*f2+8*f2*f2-2*f*p-z), axis=-1)
    lfield = diagonal*field-coupling*memory-curvature
    lmemory = (1-z)*memory-coupling*field
    residual = np.stack((lfield, lmemory), axis=1)-sigma**2*pair-2*omega*sigma*pair[:, :, ::-1]
    a, b = pair[:, :, 0], pair[:, :, 1]
    twice_energy = h*(sigma**2*np.sum(pair*pair)+2*omega*sigma*np.sum(a*b))
    if twice_energy <= 0:
        raise ValueError("mode has nonpositive rotating energy")
    overlap = h*(lmemory[:, 0]@template)
    # The left probes have phase-space components (L_+ a, sigma b) and (L_- b, -sigma a).
    exterior = r >= 120
    dual_norm = np.sqrt(norm(lfield[exterior])**2+norm(lmemory[exterior])**2
                        +sigma**2*norm(pair[exterior])**2)
    detected = {"residual": norm(residual)/norm(pair), "tail_l2_ratio": norm(pair[exterior])/norm(pair),
                "twice_rotating_energy": float(twice_energy), "energy_fraction": float(overlap**2/(twice_energy*(1-z))),
                "dual_tail_over_norm": float(dual_norm), "terminal_projection": float(abs(overlap))}
    return detected, pair


def scan(r, f, psi, omega):
    h = r[0]
    z = omega*omega

    def get(sigma):
        if np.min(np.diag(potentials(np.array(0.), z, sigma, "memory"))) <= 0:
            raise ValueError("probe left the common evanescent band")
        return potentials(f, z, sigma, "memory")

    endpoints, roots = brackets(lambda sigma: inertia(get(sigma), h), *BAND)
    template = terminal_template(r, psi[1], h)
    rows, vectors = [], []
    start = np.resize([.31, .82, -.26], 2*r.size)
    for a, b in roots:
        sigma = (a+b)/2
        value, y = eigsh(radial_matrix(get(sigma), h), k=1, sigma=1e-8, which="LM", v0=start, tol=1e-11)
        mode, pair = mode_metrics(r, f, omega, sigma, y.reshape((-1, 2)) @ ROT.T, template)
        rows.append({"sigma": sigma, "bracket": [a, b], "schur_eigenvalue": float(value[0]), **mode})
        vectors.append(pair)
    vectors = np.asarray(vectors).reshape((-1, r.size, 2, 2))
    sigma = np.asarray([row["sigma"] for row in rows])[:, None]
    a = vectors[:, :, :, 0].reshape(len(rows), 2*r.size)
    b = vectors[:, :, :, 1].reshape(len(rows), 2*r.size)
    norm = np.sqrt(np.asarray([row["twice_rotating_energy"] for row in rows]))[:, None]
    gram = h*((a/norm) @ ((sigma**2*a+2*omega*sigma*b)/norm).T
              + (sigma*b/norm) @ (sigma*b/norm).T)
    defect = float(np.max(np.abs(gram-np.eye(len(rows))), initial=0.))
    return {"counts": endpoints, "modes": rows,
            "energy_gram_defect": defect,
            "total_energy_fraction": sum(row["energy_fraction"] for row in rows)}, vectors


def audit(root):
    for name, digest in HASHES.items():
        with (root/ARCHIVE/name).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError("archived profile changed")
    summary = json.loads((root/ARCHIVE/"summary.json").read_text(encoding="utf-8"))
    omega = np.sqrt(summary["z"])
    grids, raw = [], {}
    with np.load(root/ARCHIVE/"radial_profile.npz", allow_pickle=False) as data:
        for key, (radius, h) in zip(("coarse", "fine"), GRIDS, strict=True):
            r = np.arange(h, radius, h)
            f, psi, _ = core_profile(r, data, omega)
            result, modes = scan(r, f, psi, omega)
            vacuum, _ = scan(r, np.zeros_like(f), psi, omega)
            grids.append({"radius": radius, "spacing": h, "vacuum_counts": vacuum["counts"], **result})
            raw.update({key+"_r": r, key+"_modes": modes})
    coarse, fine = grids
    first, second = coarse["modes"], fine["modes"]
    same = len(first) == len(second)
    shift = max((abs(a["sigma"]-b["sigma"]) for a, b in zip(first, second)), default=0.) if same else None
    overlap_error = abs(coarse["total_energy_fraction"]-fine["total_energy_fraction"])
    valid = (same and shift <= .003 and overlap_error <= .025
             and all(row["vacuum_counts"] == [0, 0] and row["total_energy_fraction"] <= 1.001
                     and row["energy_gram_defect"] <= 1e-4
                     and all(m["residual"] <= 2e-7 and m["tail_l2_ratio"] <= 1e-4 for m in row["modes"])
                     for row in grids))
    outcome = "inconclusive"
    if valid:
        qualifies = all(row["total_energy_fraction"] >= .05
                        and max((m["energy_fraction"] for m in row["modes"]), default=0.) >= .005 for row in grids)
        misses = all(row["total_energy_fraction"] < .05 or
                     max((m["energy_fraction"] for m in row["modes"]), default=0.) < .005 for row in grids)
        if qualifies:
            outcome = "resolved-bound-overlap"
        elif misses:
            outcome = "no-resolved-bound-overlap-in-inset"
    return ({"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
             "numpy": np.__version__, "scipy": scipy.__version__, "omega": omega, "band": BAND,
             "grids": grids, "max_mode_shift": shift, "overlap_refinement_difference": overlap_error,
             "outcome": outcome}, raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    output.mkdir(exist_ok=False)
    result, raw = audit(Path(__file__).resolve().parents[3])
    np.savez_compressed(output/"modes.npz", **raw)
    with (output/"summary.json").open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")
