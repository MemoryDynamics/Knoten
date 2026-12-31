"""One fixed-grid replacement for the exhausted receiver sensitivity solve."""

from __future__ import annotations

import argparse
import json
from math import pi, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.integrate import simpson

from experiments.current.reference import shared_memory_receiver_profile as baseline
from experiments.current.reference.receiver_radial_linear import solve_dirichlet_robin


BASE = "4cd79a39821a08fcd0ff750e1bf129162ae99100"
INTERVALS = (32_000, 64_000)


def at_grid_origin(y, h):
    return (4*y[1]-y[2])/(2*h)


def sensitivity(z, alpha, level, profile, intervals):
    nu, amp, lam = baseline.scales(z, alpha)
    _, dr, ddr = baseline.response(z, alpha)
    sol, s, _, _ = profile
    grid = np.linspace(0, s[-1], intervals+1)
    v = baseline.unscale(grid, *sol.sol(grid))
    f = amp*v
    p = f+dr*f*(1+f*f)*(1+3*f*f)
    potential = nu-3*v*v+5*v**4
    outer = grid[-1]*(1+dr)*f[-1]/(2*lam**2*sqrt(nu))
    y, residual = solve_dirichlet_robin(grid, potential, grid*p/lam**2, sqrt(nu), outer)
    if not np.isfinite(y).all() or residual > 1e-8:
        raise ValueError("fixed sensitivity linear residual failed")
    h = grid[1]
    f_z = np.empty_like(y)
    f_z[0] = at_grid_origin(y, h)
    f_z[1:] = y[1:]/grid[1:]
    data, _ = baseline.measure(z, alpha, level, profile)
    radial = 4*pi*simpson(grid*grid*p*f_z, x=grid)/lam**3
    data.update(slope=data["norm_u_sq"]+(dr+2*z*ddr)*data["norm_F_sq"]+4*z*radial,
                tangent_intervals=intervals, tangent_residual=residual)
    return data, (grid/lam, f, f_z)


def audit(root):
    for path in (Path(baseline.__file__), Path(__file__).with_name("receiver_radial_linear.py")):
        relative = path.resolve().relative_to(root).as_posix()
        if check_output(["git", "diff", "--name-only", BASE, "--", relative], cwd=root).strip():
            raise ValueError("the frozen profile source or direct solver changed")
    z = baseline.central_z()
    alpha = 1/(1-z)
    levels, dz = baseline.LEVELS, baseline.STEP_Z
    centers = [baseline.solve_profile(baseline.scales(z)[0], level) for level in levels]
    results, profiles = {}, {}
    valid = True
    for model, coefficient in (("memory", None), ("instant", alpha)):
        coarse, _ = sensitivity(z, coefficient, levels[0], centers[0], INTERVALS[0])
        fine, profile = sensitivity(z, coefficient, levels[1], centers[1], INTERVALS[1])
        minus, _ = baseline.measure(z-dz, coefficient, levels[1])
        plus, _ = baseline.measure(z+dz, coefficient, levels[1])
        stencil = (plus["charge"]-minus["charge"])/(sqrt(z+dz)-sqrt(z-dz))
        check = max(baseline.relative(coarse[name], fine[name]) for name in ("slope", "charge"))
        slope_check = baseline.relative(fine["slope"], stencil)
        valid &= check <= 2e-4 and slope_check <= 1e-3
        results[model] = {"coarse": coarse, "fine": fine, "stencil_minus": minus, "stencil_plus": plus,
                          "stencil_slope": stencil, "domain_refinement_error": check,
                          "stencil_error": slope_check, "slope_over_charge": fine["slope"]/fine["charge"]}
        profiles["radius"], profiles["u"], profiles[model+"_f_z"] = profile
    profiles["m"] = (profiles["u"]+profiles["u"]**3)/(1-z)
    outcome = "profile-comparison-inconclusive"
    if valid:
        outcome = ("both-negative-slope" if all(row["slope_over_charge"] < -10 for row in results.values())
                   else "slope-margin-not-met")
    return ({"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
             "base": BASE, "numpy": np.__version__, "scipy": scipy.__version__,
             "nu": baseline.scales(z)[0], "z": z, "instant_alpha": alpha,
             "profiles": results, "outcome": outcome}, profiles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    output.mkdir(exist_ok=False)
    report, profile = audit(Path(__file__).resolve().parents[3])
    np.savez(output/"radial_profile.npz", **profile)
    pending = output/"summary.json.pending"
    with pending.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write("\n")
    pending.replace(output/"summary.json")


if __name__ == "__main__":
    main()
