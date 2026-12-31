"""Critical L3 brake: discriminate vanishing power from finite total work."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
from subprocess import check_output

import numpy as np

from emergenz_knoten import core
from experiments.current.reference.fifo_l3_brake import SEEDS, brake, cone
from experiments.current.reference.fifo_l3_projected_return import CFG, DIGEST, SOURCE
from experiments.current.reference.fifo_l3_switch_off import BASE, HORIZON, Zero, continue_path


WINDOWS = 10


def cubic_rate(weights):
    age = np.arange(len(weights))
    mu1, mu2, mu3 = (float(weights @ age**j) for j in (1, 2, 3))
    return (155/324)*mu3 / ((11/18)*(mu1+mu2)/2)


def compare(velocities, h, gamma, rate):
    if velocities.shape != (WINDOWS*h, 2) or not np.isfinite(velocities).all():
        raise ValueError("ten finite windows required")
    speed2 = np.sum(velocities**2, axis=1)
    work = gamma*speed2.reshape(WINDOWS, h).sum(axis=1)
    middle = len(velocities)//2
    a, b = map(float, (speed2[middle-1], speed2[-1]))
    chords = np.array([velocities[end-h:end].sum(axis=0) for end in (middle, 2*middle)])
    norms = np.linalg.norm(chords, axis=1)
    result = dict(work=work.tolist(), initial_sq=a, final_sq=b)
    if min(a, b, *norms) <= 0.:
        return dict(**result, forecast_ok=False)
    slope = (1/b-1/a)/(2*rate*middle)
    predicted = float(gamma*np.log1p(2*rate*a*middle)/(2*rate))
    relative = float(work[WINDOWS//2:].sum()/predicted-1)
    cosine = float((chords[0]@chords[1])/np.prod(norms))
    ok = 0.90 <= slope <= 1.10 and abs(relative) <= 0.05 and cosine >= 0.995
    return dict(**result, slope=slope, predicted=predicted, relative=relative, cosine=cosine,
                forecast_ok=ok)


def inside(record):
    return record["distance"] > 0. and record["min_forward"] > 0. and (
        record["max_speed"] < 0.68 and record["side_margin"] > 0.
    )


def verdict(rows):
    if not all(r["critical_cone"] for r in rows):
        return "entry-unresolved"
    return "critical-tail" if all(r["forecast_ok"] for r in rows) else "finite-window-miss"


def audit(root, destination):
    def git(*args):
        return check_output(["git", *args], cwd=root, text=True).strip()

    if not Path(core.__file__).resolve().is_relative_to(root/"src"):
        raise ValueError("expected local core")
    if git("diff", "--name-only", BASE, "--", "src") or git(
        "ls-files", "--others", "--exclude-standard", "--", "src"
    ) or git("diff", "--name-only", "HEAD", "--", "experiments/current/reference"):
        raise ValueError("source mismatch")
    info = json.loads((root/SOURCE).read_bytes())
    source = (root/SOURCE).with_suffix(".npy")
    with source.open("rb") as stream:
        if (file_digest(stream, "sha256").hexdigest() != DIGEST or info["future_sha256"] != DIGEST
                or info["outcome"] != "clock" or core.memory_horizon(CFG) != HORIZON
                or tuple(r["seed"] for r in info["silent"]) != SEEDS):
            raise ValueError("unexpected archive")
    past = np.load(source, allow_pickle=False)[1, :, -HORIZON:]
    if past.shape != (8, HORIZON, 2) or not np.isfinite(past).all():
        raise ValueError("invalid paths")
    w = core.exponential_memory_weights(CFG.alpha, HORIZON, memory_mass=CFG.memory_mass)
    rate = cubic_rate(w)
    cfg, gamma = brake(1.)
    if abs(cfg.eta*(11/18)*(199-2599*0.995**HORIZON)-1.) > 1e-13:
        raise ArithmeticError("critical normalization failed")
    raw = np.empty((len(past), WINDOWS*HORIZON, 2))
    rows = []
    for seed, prefix, future in zip(SEEDS, past, raw, strict=True):
        future[:] = continue_path(prefix, cfg, len(future), Zero)
        velocity = np.diff(future, axis=0, prepend=prefix[-1:])
        stats = compare(velocity, HORIZON, gamma, rate)
        end = cone(future[-HORIZON:])
        end.pop("entered")  # The supercritical lower speed bound is not applicable.
        rows.append(dict(seed=seed, end=end, critical_cone=inside(end), **stats))
    with destination.open("xb") as stream:
        np.save(stream, raw, allow_pickle=False)
    with destination.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(head=git("rev-parse", "HEAD"), base=BASE, numpy=np.__version__, source=DIGEST,
                raw_sha256=digest, gamma=gamma, eta=cfg.eta, rate=rate,
                rows=rows, outcome=verdict(rows))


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
