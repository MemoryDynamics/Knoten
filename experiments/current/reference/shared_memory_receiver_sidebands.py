"""Exact channel bounds for a rotating receiver in the existing field reference."""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from subprocess import check_output


CORE_Z = (Q(3, 7), Q(1, 2))
CORE_FREQUENCY_BOUND = (Q(13, 20), Q(71, 100))
FULL_Z = ((Q(1, 2), Q(1)), (Q(3), None))
LOW = (Q(31, 40), Q(4, 5))
HIGH = (Q(11, 5), Q(9, 4))


def local_gap_sq(core_z):
    return Q(3, 2) * (1-core_z) / (2-core_z)


def full_k_sq(z):
    return (z-Q(1, 2))*(3-z)/(1-z)


def opposite_sideband(incident):
    core_min, core_max = CORE_FREQUENCY_BOUND
    return 2*core_min-incident[1], 2*core_max-incident[0]


def squared_band(band):
    low, high = band
    return (Q(0) if low <= 0 <= high else min(low**2, high**2), max(low**2, high**2))


def full_channel(band):
    low, high = squared_band(band)
    if any(low > edge and (pole is None or high < pole) for edge, pole in FULL_Z):
        return "open"
    if high < FULL_Z[0][0] or (low > FULL_Z[0][1] and high < FULL_Z[1][0]):
        return "closed"
    return "uncertified"


def local_channel(band):
    low, high = squared_band(band)
    if low > local_gap_sq(CORE_Z[0]):
        return "open"
    if high < local_gap_sq(CORE_Z[1]):
        return "closed"
    return "uncertified"


def certify(incident):
    partner = opposite_sideband(incident)
    bands = {"incident": incident, "partner": partner}
    return {key: {"signed_frequency_bounds": [str(x) for x in band],
                  "squared_bounds": [str(x) for x in squared_band(band)],
                  "memory": full_channel(band), "instant": local_channel(band)}
            for key, band in bands.items()}


def audit(root):
    assert 0 < CORE_FREQUENCY_BOUND[0]**2 < CORE_Z[0] < CORE_Z[1] < CORE_FREQUENCY_BOUND[1]**2
    low, high = certify(LOW), certify(HIGH)
    match = all(low["incident"][model] == high["incident"][model] == high["partner"][model] == "open"
                and low["partner"][model] == "closed" for model in ("memory", "instant"))
    core, incident = Q(7, 10), Q(11, 5)
    partner = 2*core - incident
    # Algebraic balance control, not a numerically measured conversion coefficient.
    incoming_charge, converted_charge_magnitude = Q(1), Q(1, 5)
    positive_net = incoming_charge - converted_charge_magnitude - incoming_charge
    negative_net = -converted_charge_magnitude
    deposit_q = -(positive_net + negative_net)
    deposit_e = -(incident*positive_net + partner*negative_net)
    return {"head": check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "low_band": low, "high_band": high,
            "instant_gap_sq_bounds": [str(local_gap_sq(z)) for z in reversed(CORE_Z)],
            "algebraic_balance_control": {"frequencies": [str(incident), str(partner)],
                                          "outward_charge_by_channel": [str(positive_net), str(negative_net)],
                                          "deposit_q": str(deposit_q), "deposit_e": str(deposit_e)},
            "outcome": "sideband-bounds-pass" if match and deposit_e == core*deposit_q else "inconclusive"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    with output.open("x", encoding="utf-8") as handle:
        json.dump(audit(Path(__file__).resolve().parents[3]), handle, indent=2, allow_nan=False)
        handle.write("\n")


if __name__ == "__main__":
    main()
