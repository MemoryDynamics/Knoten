"""Plot the first registered trajectory from each brake arm, without simulation."""

import argparse
import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter


ARCHIVE = Path(__file__).resolve().parents[3] / "reports/project/meta/preregistration"
FIRST = ARCHIVE / "fifo_l3_brake_2026-12-28.json"
SECOND = ARCHIVE / "fifo_l3_critical_brake_2026-12-30.json"
H = 2400
INK = "#162e37"
MUTED = "#54676d"
COLORS = ("#006da2", "#b54323", "#147557")
LABELS = ("G = 1,01", "G = 1", "G = 0,5")
MARKERS = ("o", "s", "^")


def series():
    past = np.load(ARCHIVE/"fifo_l3_switch_off_2026-12-27.npy", allow_pickle=False)[1, 0, -H:]
    raw = np.load(FIRST.with_suffix(".npy"), allow_pickle=False)
    direct = np.load(SECOND.with_suffix(".npy"), allow_pickle=False)[0]
    loads = json.loads(FIRST.read_bytes())["loads"]
    critical = json.loads(SECOND.read_bytes())["gamma"]
    paths = [raw["near"][0], direct, raw["control"][0]]
    gammas = [loads["near"]["gamma"], critical, loads["control"]["gamma"]]
    e = past[-1]-past[-2]
    e /= np.linalg.norm(e)
    frame = np.array([e, [e[1], -e[0]]]).T
    curves = []
    for path, gamma in zip(paths, gammas, strict=True):
        xy = (np.vstack((past[-1], path))-past[-1]) @ frame
        lengths = np.linalg.norm(np.diff(xy, axis=0), axis=1).reshape(-1, H)
        curves.append((xy, np.sum(lengths, axis=1), gamma*np.sum(lengths**2, axis=1)))
    return (past-past[-1]) @ frame, curves


def draw(output):
    prior, curves = series()
    plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#a7b3b8",
                         "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED})
    fig = plt.figure(figsize=(11, 8.3), facecolor="white")
    spec = fig.add_gridspec(2, 2, left=0.084, right=0.963, bottom=0.15, top=0.825,
                            hspace=0.61, wspace=0.23, height_ratios=(1.03, 1))
    orbit, travel, work = fig.add_subplot(spec[0, :]), fig.add_subplot(spec[1, 0]), fig.add_subplot(spec[1, 1])
    fig.text(0.055, 0.946, "L3 unter Last: Vom Kreis zur gerichteten Bewegung",
             fontsize=19, weight="bold")
    fig.text(0.055, 0.904, "Gleicher Startzustand, drei Bremsstärken. Kein neuer Zufallsimpuls.",
             fontsize=12, color=MUTED)
    for ax in (orbit, travel, work):
        ax.spines[["right", "top"]].set_visible(False)
        ax.tick_params(length=0, pad=6)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dce3e6", linewidth=0.75)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}".replace(".", ",")))
    orbit.set_aspect("equal", adjustable="box")
    orbit.set(xlim=(-1.32, 7.35), ylim=(-0.34, 2.03), xticks=range(-1, 8), yticks=[0, 1, 2])
    orbit.plot(*prior.T, color=MUTED, lw=2, zorder=1)
    orbit.text(-0.02, 0.91, "vor der\nLast", ha="center", va="center", color=MUTED)
    orbit.text(1.42, 1.65, "Bahn in der Ebene", fontsize=13, weight="bold")
    orbit.text(1.42, 1.32, "Start bei (0, 0)  ·  gleiche Achsenmaßstäbe", fontsize=10, color=MUTED)
    for i, (xy, length, energy) in enumerate(curves):
        color, marker = COLORS[i], MARKERS[i]
        orbit.plot(*xy.T, color=color, lw=3 if not i else 2.2, ls="--" if i == 1 else "-")
        orbit.plot(*xy[-1], marker, color=color, ms=7)
        if i == 2:
            orbit.annotate(LABELS[i], xy[-1], xytext=(0.65, -0.22), color=color, ha="left",
                           arrowprops={"arrowstyle": "-", "color": color})
        else:
            orbit.text(xy[-1, 0]+0.12, xy[-1, 1]-0.18 if i else xy[-1, 1]+0.08,
                       LABELS[i], color=color, weight="bold")
        for ax, values in ((travel, length), (work, energy)):
            ax.plot(np.arange(1, len(values)+1), values, color=color, marker=marker, lw=2, ms=6)
            ax.set(xticks=[1, 2, 4, 6, 8, 10], xlim=(0.65, 10.35))
            ax.set_xlabel("Speicherfenster", color=MUTED, labelpad=5)
    travel.set(ylim=(-0.04, 0.9), yticks=[0, 0.2, 0.4, 0.6, 0.8])
    work.set(ylim=(-0.021, 0.50), yticks=[0, 0.1, 0.2, 0.3, 0.4])
    for ax, title in ((travel, "Strecke je Fenster"), (work, "Bremsarbeit je Fenster")):
        ax.set_title(title, fontsize=14, weight="bold", loc="left", pad=12)
    handles = [Line2D([], [], color=c, marker=m, lw=2, label=t) for c, m, t in
               zip(COLORS, MARKERS, LABELS, strict=True)]
    fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.055, 0.043),
               frameon=False, ncol=3, borderaxespad=0.)
    fig.text(0.945, 0.057, "G = wirksame Kopplung  ·  Schwelle bei G = 1",
             ha="right", fontsize=10, color=MUTED)
    fig.text(0.06, 0.018, "Seed 403000  ·  Modelleinheiten  ·  2400 Schritte pro Fenster  ·  "
             "Kontrolle G = 0,5 endet nach zwei Fenstern.", fontsize=10, color=MUTED)
    with output.open("xb") as stream:
        fig.savefig(stream, format="png", dpi=154)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    draw(parser.parse_args().output)
