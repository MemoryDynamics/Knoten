"""One fixed radial receiver, with sensitivity and independent charge stencil."""

from __future__ import annotations

import argparse
import json
from math import pi, sqrt
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.integrate import simpson, solve_bvp
from scipy.optimize import brentq
from scipy.special import expit


NU_TARGET = 7 / 40
STEP_Z = 1e-6
LEVELS = ((30, 701, 5001, 2e-7), (44, 1101, 10001, 2e-9))


def response(z, alpha=None):
    if alpha is None:
        d = 1-z
        return (1/d, 1/d**2, 2/d**3)
    return (1+alpha*z, alpha, 0.)


def scales(z, alpha=None):
    r, _, _ = response(z, alpha)
    linear, cubic, quintic = 2.5-z-r, 4*r-7, 8-3*r
    return linear*quintic/cubic**2, sqrt(cubic/quintic), cubic/sqrt(quintic)


def central_z():
    return brentq(lambda z: scales(z)[0]-NU_TARGET, 0.488, 0.49, xtol=2e-15)


def unscale(s, y, dy):
    return np.divide(y, s, out=dy.copy(), where=s != 0)


def solve_profile(nu, level):
    pad, nodes, samples, tol = level
    top = (1+sqrt(1-4*nu))/2
    depth = -(nu*top/2-top*top/4+top**3/6)
    radius = 2*(9/(64*sqrt(3)))/depth
    end = radius+pad
    mesh = np.linspace(0, end, nodes)
    wall = expit(sqrt(3)/2*(radius-mesh))
    seed = np.sqrt(top*wall)
    guess = np.vstack((mesh*seed, seed-mesh*sqrt(3)/4*seed*(1-wall)))

    def fun(s, y):
        v = unscale(s, y[0], y[1])
        return np.vstack((y[1], y[0]*(nu-v*v+v**4)))

    def bc(a, b):
        return np.array([a[0], b[1]+sqrt(nu)*b[0]])

    sol = solve_bvp(fun, bc, mesh, guess, tol=tol, max_nodes=30_000)
    if not sol.success:
        raise ValueError(f"fixed radial solve failed: {sol.message}")
    s = np.linspace(0, end, samples)
    y = sol.sol(s)
    f = unscale(s, *y)
    derivative = np.divide(y[1]-f, s, out=np.zeros_like(s), where=s != 0)
    i2, i4 = [simpson(s*s*f**p, x=s) for p in (2, 4)]
    virial = abs(nu*i2-i4/4)/i2
    residual = float(np.max(np.abs(sol.sol(s, 1)[1]-fun(s, y)[1])))
    if not (0.7 < f[0] < 1 and np.min(f) >= -1e-10 and f[-1] < 1e-5
            and np.max(derivative) <= 1e-7 and virial < 1e-6 and residual < 1e-5):
        raise ValueError("radial profile, boundary tail or virial control failed")
    return sol, s, f, {"nodes": len(sol.x), "extent": end, "normalized_center": f[0],
                       "normalized_tail": f[-1], "virial_error": virial, "ode_residual": residual}


def measure(z, alpha, level, profile=None, *, sensitivity=False):
    nu, amp, lam = scales(z, alpha)
    _, dr, ddr = response(z, alpha)
    sol, s, f_unit, checks = solve_profile(nu, level) if profile is None else profile
    r = s/lam
    f = amp*f_unit
    source = f*(1+f*f)

    def radial(values):
        return 4*pi*simpson(r*r*values, x=r)

    i, j = radial(f*f), radial(source*source)
    data = {**checks, "norm_u_sq": i, "norm_F_sq": j, "charge": sqrt(z)*(i+dr*j)}
    if not sensitivity:
        return data, None

    def coeff(s_):
        v = unscale(s_, *sol.sol(s_))
        f_ = amp*v
        p = f_+dr*f_*(1+f_*f_)*(1+3*f_*f_)
        return nu-3*v*v+5*v**4, p

    def tangent(s_, y):
        potential, p = coeff(s_)
        return np.vstack((y[1], potential*y[0]-s_*p/lam**2))

    end = s[-1]
    outer = end*(1+dr)*f[-1]/(2*lam**2*sqrt(nu))

    def tangent_bc(a, b):
        return np.array([a[0], b[1]+sqrt(nu)*b[0]-outer])

    dz = solve_bvp(tangent, tangent_bc, sol.x, np.zeros_like(sol.y),
                   tol=level[-1], max_nodes=30_000)
    if not dz.success:
        raise ValueError(f"fixed sensitivity solve failed: {dz.message}")
    f_z = unscale(s, *dz.sol(s))
    p = coeff(s)[1]
    data["slope"] = i+(dr+2*z*ddr)*j+4*z*radial(p*f_z)
    return data, np.stack((r, f, f_z))


def relative(a, b):
    return abs(a-b)/max(1, abs(a), abs(b))


def audit(root):
    z = central_z()
    alpha = 1/(1-z)
    centers = [solve_profile(scales(z)[0], level) for level in LEVELS]
    results = {}
    profiles = {}
    valid = True
    for model, coefficient in (("memory", None), ("instant", alpha)):
        coarse, _ = measure(z, coefficient, LEVELS[0], centers[0], sensitivity=True)
        fine, profile = measure(z, coefficient, LEVELS[1], centers[1], sensitivity=True)
        minus, _ = measure(z-STEP_Z, coefficient, LEVELS[1])
        plus, _ = measure(z+STEP_Z, coefficient, LEVELS[1])
        stencil = (plus["charge"]-minus["charge"])/(sqrt(z+STEP_Z)-sqrt(z-STEP_Z))
        check = max(relative(coarse[field], fine[field]) for field in ("slope", "charge"))
        slope_check = relative(fine["slope"], stencil)
        valid &= check <= 2e-4 and slope_check <= 1e-3
        results[model] = {"coarse": coarse, "fine": fine, "stencil_minus": minus, "stencil_plus": plus,
                          "stencil_slope": stencil, "domain_refinement_error": check,
                          "stencil_error": slope_check, "slope_over_charge": fine["slope"]/fine["charge"]}
        profiles[model+'_f_z'] = profile[2]
        profiles["radius"], profiles["u"] = profile[:2]
    profiles["m"] = (profiles["u"]+profiles["u"]**3)/(1-z)
    outcome = "profile-comparison-inconclusive"
    if valid:
        outcome = ("both-negative-slope" if all(row["slope_over_charge"] < -10 for row in results.values())
                   else "slope-margin-not-met")
    return ({"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
             "numpy": np.__version__, "scipy": scipy.__version__, "nu": scales(z)[0],
             "z": z, "instant_alpha": alpha, "profiles": results, "outcome": outcome}, profiles)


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
