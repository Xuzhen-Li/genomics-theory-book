"""Figure 6.3: Poisson versus overdispersed substitution counts on equal-length lineages.

Usage: python -B fig06_3_overdispersed_clock.py OUTDIR
Seed 20261126.

Panel (a) draws 48 lineages of equal duration. Under a Poisson clock each
lineage count is Poisson with mean 12, so the index of dispersion
R = Var / Mean is near 1. Under an overdispersed clock each lineage first
draws a gamma rate multiplier with mean 1 and shape 2, then a Poisson
count, which raises R above 1.
Panel (b) plots the realised R for both simulations against the Poisson
expectation R = 1. The figure is a simulation, not a replot of published
counts. Published dispersion indices are cited in the chapter caption.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

SEED = 20261126
N_LIN = 48
MEAN = 12.0
GAMMA_SHAPE = 2.0


def dispersion(counts):
    counts = np.asarray(counts, dtype=float)
    return float(counts.var(ddof=1) / counts.mean())


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig06_3_overdispersed_clock"
    rng = np.random.default_rng(SEED)

    poisson = rng.poisson(MEAN, N_LIN)
    rates = rng.gamma(GAMMA_SHAPE, 1.0 / GAMMA_SHAPE, N_LIN)
    over = rng.poisson(MEAN * rates)
    r_pois = dispersion(poisson)
    r_over = dispersion(over)
    print("Figure 6.3 dispersion")
    print("  Poisson mean %.3f var %.3f R %.3f" % (poisson.mean(), poisson.var(ddof=1), r_pois))
    print("  overdispersed mean %.3f var %.3f R %.3f" % (over.mean(), over.var(ddof=1), r_over))

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.52, 0.72])
    ax_b = fig.add_axes([0.72, 0.16, 0.24, 0.72])

    x = np.arange(1, N_LIN + 1)
    ax_a.plot(x, poisson, "o", ms=3.4, color=bs.BLUE, mec="none", label="Poisson clock", zorder=3)
    ax_a.plot(x, over, "s", ms=3.2, color=bs.ORANGE, mec="none", label="overdispersed clock", zorder=3)
    ax_a.axhline(MEAN, color="#333333", lw=0.8, ls="--", zorder=2)
    ax_a.set_xlim(0, N_LIN + 1)
    # Bottom padding keeps y = 0 markers clear of the axis spine.
    # Extra headroom keeps the high counts, including lineage 34, clear of the legend.
    ax_a.set_ylim(-2.0, max(28, int(over.max()) + 12))
    ax_a.set_yticks([0, 10, 20, 30, 40])
    ax_a.set_xlabel("Lineage")
    ax_a.set_ylabel("Substitutions on the lineage")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7, handletextpad=0.4, borderaxespad=0.3)
    # Place the mean label left of the legend and above the dashed line.
    ax_a.text(1.2, MEAN + 1.15, "mean 12", fontsize=7, color="#333333", ha="left", va="bottom")

    labels = ["Poisson\nsimulation", "Overdispersed\nsimulation"]
    values = [r_pois, r_over]
    colors = [bs.BLUE, bs.ORANGE]
    ypos = [1, 0]
    ax_b.barh(ypos, values, color=colors, height=0.62, zorder=2)
    ax_b.axvline(1.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_b.set_yticks(ypos)
    ax_b.set_yticklabels(labels)
    ax_b.set_xlabel("Index of dispersion R")
    xmax = max(4.5, r_over + 1.6)
    ax_b.set_xlim(0, xmax)
    ax_b.set_ylim(-0.55, 1.7)
    for y, val in zip(ypos, values):
        # Keep the number clear of the dashed R = 1 line.
        label_x = 1.18 if val < 1.15 else val + 0.12
        ax_b.text(label_x, y, "%.2f" % val, va="center", ha="left", fontsize=7, color="#000000")
    ax_b.text(1.12, 1.52, "R = 1", fontsize=7, color="#333333", ha="left", va="bottom")

    ax_a.text(-0.12, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.28, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig06_3_overdispersed_clock")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    if "<dc:date>" in text:
        text = text.replace(
            text.split("<dc:date>")[1].split("</dc:date>")[0],
            "2026-12-19T00:00:00",
        )
        open(svg, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
