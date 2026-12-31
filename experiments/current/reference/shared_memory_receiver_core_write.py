"""One fixed backward-preparation test at the archived radial rotating core."""

import argparse
import json
from hashlib import file_digest
from pathlib import Path
from subprocess import check_output

import numpy as np
import scipy
from scipy.interpolate import CubicSpline


ARCHIVE = Path("reports/dynamics/rotation/shared_memory_receiver_profile_fixed_grid_2026-12-15")
HASHES = {"summary.json": "bbdb1f59a880187ef8d3cb28478ffa5803e68caddbef050ff10337b969590db9",
          "radial_profile.npz": "aa429982d743734281d04dbe94f346da638a384a2e7366813ab75125b0b49ed2"}
LENGTH, START = 2304., 1024.
SPACINGS = (.5, .25)


def radial_second(values, h):
    # Odd reflection of r*u through both zero Dirichlet boundaries.
    padded = np.r_[-values[0], 0., values, 0., -values[-1]]
    return (-padded[:-4]+16*padded[1:-3]-30*values+16*padded[3:-1]-padded[4:])/(12*h*h)


def operators(f, omega, h):
    z = omega*omega
    f2 = f*f
    p = f*(1+f2)/(1-z)
    parallel, transverse = 1+3*f2, 1+f2
    u_parallel = 2.5 + 21*f2 + 40*f2*f2 - 6*f*p - z
    u_transverse = 2.5 + 7*f2 + 8*f2*f2 - 2*f*p - z

    def apply(q):
        u, m = q
        return np.array([u_parallel*u.real+1j*u_transverse*u.imag
                         -parallel*m.real-1j*transverse*m.imag-radial_second(u, h),
                         (1-z)*m-parallel*u.real-1j*transverse*u.imag])

    return apply


def evolve(apply, omega, q, v, dt, count):
    q, v = q.copy(), v.copy()
    angle = 2*omega*dt
    rotation = np.exp(-1j*angle)
    drift = dt*np.exp(-.5j*angle)*np.sinc(angle/(2*np.pi))
    v -= .5*dt*apply(q)
    for step in range(count):
        q += drift*v
        v *= rotation
        v -= (.5 if step == count-1 else 1.)*dt*apply(q)
    return q, v


def core_profile(r, data, omega):
    z = omega*omega
    rr = data["radius"]
    f = CubicSpline(rr, data["u"], extrapolate=False)(np.minimum(r, rr[-1]))
    f_omega = 2*omega*CubicSpline(rr, data["memory_f_z"], extrapolate=False)(np.minimum(r, rr[-1]))
    outside = r > rr[-1]
    length = r[outside]-rr[-1]
    kappa = np.sqrt(2.5-z-1/(1-z))
    kappa_omega = -omega*(1+1/(1-z)**2)/kappa
    tail = rr[-1]/r[outside]*np.exp(-kappa*length)
    f_omega[outside] = tail*(f_omega[outside]-kappa_omega*length*f[outside])
    f[outside] *= tail
    p = f*(1+f*f)/(1-z)
    p_omega = (1+3*f*f)*f_omega/(1-z)+2*omega*p/(1-z)
    return f, r*np.array([f, p]), r*np.array([f_omega, p_omega])


def terminal_template(r, p, h):
    envelope = np.where((r > 12) & (r < 48), np.sin(np.pi*(r-12)/36)**8, 0.)
    shape = envelope*np.cos(r-30)
    template = shape-envelope*(p@shape)/(p@envelope)
    return template/np.sqrt(h*np.sum(template**2))


def compare(h, data, omega):
    r = np.arange(h, LENGTH, h)
    f, psi, psi_omega = core_profile(r, data, omega)
    apply = operators(f, omega, h)
    dt = h/8

    def norm(q, v):
        grad = np.diff(np.r_[0., q[0], 0.])/h
        return float(np.sqrt(h*(np.sum(np.abs(q)**2+np.abs(v)**2)+np.sum(np.abs(grad)**2))))

    def projection(q, v):
        c = h*np.sum(psi*(2*omega*q.real+v.imag))
        phase = h*np.sum((psi+2*omega*psi_omega)*q.imag-psi_omega*v.real)
        return max(abs(c)/np.sqrt(h*np.sum((2*omega*psi)**2+psi**2)),
                   abs(phase)/np.sqrt(h*np.sum((psi+2*omega*psi_omega)**2+psi_omega**2)))

    def energy(q, v):
        return .5*h*float(np.sum(np.abs(v)**2 + (q.conjugate()*apply(q)).real))

    q = np.array([np.zeros_like(r), terminal_template(r, psi[1], h)], dtype=complex)
    v = np.zeros_like(q)
    e0 = energy(q, v)
    if not e0 > 0:
        raise ValueError("nonpositive template energy")
    bq, bv = evolve(apply, omega, q, v, -dt, int(START/dt))
    x = np.clip((r-120)/16, 0, 1)*np.clip((1152-r)/64, 0, 1)
    mask = x**3*(10-15*x+6*x*x)
    bq_cut, bv_cut = bq*mask, bv*mask
    if not np.isfinite(bq).all() or not np.isfinite(bv).all():
        raise ValueError("nonfinite backward evolution")
    result = {"terminal_neutral_projection": projection(q, v),
              "backward_neutral_projection": projection(bq, bv),
              "backward_energy_relative_defect": abs(energy(bq, bv)/e0-1),
              "inner_l2_floor": float(np.sqrt(h*np.sum(np.abs(bq[:, r <= 120])**2
                                                        +np.abs(bv[:, r <= 120])**2))),
              "core_l2_at_64": float(np.sqrt(h*np.sum(np.abs(bq[:, r <= 64])**2
                                                        +np.abs(bv[:, r <= 64])**2))),
              "outside_1088_l2": float(np.sqrt(h*np.sum(np.abs(bq[:, r >= 1088])**2
                                                         +np.abs(bv[:, r >= 1088])**2))),
              "removed_norm": norm(bq-bq_cut, bv-bv_cut),
              "cut_neutral_projection": projection(bq_cut, bv_cut),
              "finite_clean_start": bool(np.all(bq_cut[:, r <= 120] == 0)
                                         and np.all(bv_cut[:, r <= 120] == 0))}
    return result, (apply, q, v, bq_cut, bv_cut, r, dt, norm, projection)


def forward(omega, prepared):
    apply, q, v, bq, bv, r, dt, norm, projection = prepared
    s, sv = evolve(apply, omega, bq, bv, dt, int(START/dt))
    lab_v = sv[0]+1j*omega*s[0]
    h = r[0]
    visible = np.sqrt(h*np.sum(np.abs(s[0])**2+np.abs(lab_v)**2)
                      +np.sum(np.abs(np.diff(np.r_[0., s[0], 0.]))**2)/h)
    probe, _ = evolve(apply, omega, s, sv, dt, int(.5/dt))
    return {"terminal_error": norm(s-q, sv-v), "visible_switch_norm": float(visible),
            "neutral_switch_projection": projection(s, sv),
            "local_memory": float(np.sqrt(h*np.sum(np.abs(s[1][r <= 48])**2))),
            "local_probe_visible": float(np.sqrt(h*np.sum(np.abs(probe[0][r <= 48])**2)))}


def audit(root):
    for name, digest in HASHES.items():
        with (root/ARCHIVE/name).open("rb") as handle:
            if file_digest(handle, "sha256").hexdigest() != digest:
                raise ValueError("archived profile changed")
    summary = json.loads((root/ARCHIVE/"summary.json").read_text(encoding="utf-8"))
    omega = np.sqrt(summary["z"])
    with np.load(root/ARCHIVE/"radial_profile.npz", allow_pickle=False) as data:
        runs = [compare(h, data, omega) for h in SPACINGS]
    rows = [row for row, _ in runs]
    valid = all(row["terminal_neutral_projection"] <= 1e-12
                and row["backward_neutral_projection"] <= 1e-4
                and row["backward_energy_relative_defect"] <= .01
                and row["outside_1088_l2"] <= 1e-5
                and row["finite_clean_start"] for row in rows)
    difference = abs(rows[0]["removed_norm"]-rows[1]["removed_norm"])
    outcome = "inconclusive"
    if valid and difference <= .02:
        if all(row["inner_l2_floor"] >= .05 for row in rows):
            outcome = "fixed-exterior-cut-rejected"
        elif all(row["removed_norm"] <= .01 and row["cut_neutral_projection"] <= 1e-4 for row in rows):
            for row, prepared in runs:
                row["forward"] = forward(omega, prepared)
            if (all(r["forward"]["terminal_error"] <= .025 and r["forward"]["visible_switch_norm"] <= .02
                    and r["forward"]["neutral_switch_projection"] <= 1e-4
                    and r["forward"]["local_memory"] >= .9 and r["forward"]["local_probe_visible"] >= .08
                    for r in rows)
                    and abs(rows[0]["forward"]["local_probe_visible"]
                            -rows[1]["forward"]["local_probe_visible"]) <= .005):
                outcome = "fixed-exterior-core-write-pass"
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "numpy": np.__version__, "scipy": scipy.__version__, "rows": rows,
            "removed_norm_refinement_difference": difference, "outcome": outcome}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    result = audit(Path(__file__).resolve().parents[3])
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")
