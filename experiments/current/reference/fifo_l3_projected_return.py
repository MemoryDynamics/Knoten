"""Two-step hidden-coordinate return predicted from two visible L3 increments."""

import argparse
from dataclasses import replace
from hashlib import file_digest
import json
from math import cos, pi, sin
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_switch_off import (
    BASE, CONFIG, HORIZON, LAG, RADIUS, THETA, Zero, rms,
)


SOURCE = Path("reports/project/meta/preregistration/fifo_l3_switch_off_2026-12-27.json")
DIGEST = "68fb0e4fbe92fe92b7dba9cfb76d4feb6e2c1c200e0db33fef7d1150f6b9b938"
STEPS = tuple(4000+round(2*pi*j/(16*THETA)) for j in range(16))
CFG = replace(CONFIG, epsilon=0.)
PULSE = RADIUS/4096


def recover_head(now, earlier, theta, lag):
    """Complex position relative to the center, up to reflection in the x-axis."""
    s = sin(lag*theta)
    if abs(s) < 0.5:
        raise ValueError("poorly conditioned lag")
    velocity = complex(now, (earlier-now*cos(lag*theta))/s)
    return velocity / (-np.expm1(-1j*theta))


def mixed_slope(head, theta, config):
    """xy entry of the instantaneous drift derivative along a circular history."""
    if config.deposition_kernel != "delta" or config.dim != 2:
        raise ValueError("only a planar point writer is covered")
    age = np.arange(1, core.memory_horizon(config))
    w = config.memory_mass*config.alpha*(1-config.alpha)**age
    d = -head*np.expm1(-1j*age*theta)
    sq = abs(d)**2

    def radial(sigma, amplitude):
        return amplitude*np.exp(-sq/(2*sigma**2))/sigma**4

    factor = (radial(config.sigma_att, config.amplitude_att)
              - radial(config.sigma_rep, config.amplitude_rep))
    return float(config.eta*np.sum(w*factor*d.real*d.imag))


def predict(visible):
    v = visible[-1]-visible[-2]
    earlier = visible[-LAG-1]-visible[-LAG-2]
    head = recover_head(v, earlier, THETA, LAG)
    return mixed_slope(head, THETA, CFG)*mixed_slope(head*np.exp(1j*THETA), THETA, CFG)


def branch(history, weights, config, pulse, replay_y=None):
    state = history.copy()
    state[0, 0] += pulse
    first = core.finite_memory_step(state[0], state, weights, config, rng=Zero)
    if replay_y is not None:
        first[1] = replay_y
    state, _ = core.update_history(state, first, len(state))
    second = core.finite_memory_step(first, state, weights, config, rng=Zero)
    return float(first[0]), float(second[0])


def response(path, n, weights, pulse):
    history = path[n-HORIZON:n][::-1]
    live = branch(history, weights, CFG, pulse)
    replay = branch(history, weights, CFG, pulse, path[n, 1])
    if abs(live[0]-replay[0]) > 1e-13 or not np.isfinite(live+replay).all():
        raise ArithmeticError("direct visible write mismatch")
    return live+replay


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root / "src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ):
        raise ValueError("native source mismatch")
    info = json.loads((root/SOURCE).read_text(encoding="utf-8"))
    source = (root/SOURCE).with_suffix(".npy")
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["future_sha256"] != DIGEST
                or info["outcome"] != "clock" or info["horizon"] != core.memory_horizon(CFG)):
            raise ValueError("unexpected source")
    paths = np.load(source, allow_pickle=False)[1]
    if paths.shape != (8, 2*HORIZON, 2) or not np.isfinite(paths).all():
        raise ValueError("invalid paths")
    weights = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    predicted = np.array([[predict(path[:n, 0]) for n in STEPS] for path in paths])
    raw = np.empty((len(paths), len(STEPS), 3, 4))
    # Finish all passive controls before starting any displacement.
    for k, pulse in enumerate((0., -PULSE, PULSE)):
        for i, path in enumerate(paths):
            for j, n in enumerate(STEPS):
                raw[i, j, k] = response(path, n, weights, pulse)
                if k == 0 and np.max(abs(raw[i, j, k].reshape(2, 2)-path[n:n+2, 0])) > 1e-13:
                    raise ArithmeticError("passive playback mismatch")
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    rows = []
    for origin, block, expected in zip(info["silent"], raw, predicted, strict=True):
        derivative = (block[:, 2]-block[:, 1])/(2*PULSE)
        measured = derivative[:, 1]-derivative[:, 3]
        error = float(np.max(abs(measured-expected)))
        strength = rms(measured)
        passed = 3.7e-5 <= strength <= 4.0e-5 and error <= 1e-8
        rows.append(dict(seed=origin["seed"], predicted=expected.tolist(), measured=measured.tolist(),
                         rms=strength, max_error=error, passed=passed))
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, pulse=PULSE, steps=STEPS, rows=rows,
                outcome="projected-return" if all(r["passed"] for r in rows) else "inconclusive")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    dest = parser.parse_args().output
    if dest.with_suffix(".npy").exists():
        raise FileExistsError("raw responses already exist")
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3], dest.with_suffix(".npy")),
                  handle, indent=2, allow_nan=False)
        handle.write("\n")
