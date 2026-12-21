"""Figure 2.5: partial-selfing equilibrium FIS = s/(2-s), and approach to that equilibrium.

Usage: python -B fig02_5_selfing_fis_equilibrium.py OUTDIR
No random numbers.

Panel (a). Equilibrium inbreeding coefficient under mixed mating,
F = s / (2 - s), for selfing rate s from 0 to 1. Markers are drawn at
s = 0, 0.20, 0.50, 0.80, 0.95 and 1.

Panel (b). Deterministic recursion F_{t+1} = (s/2) * (1 + F_t), starting
from F_0 = 0, for s = 0.20, 0.50, 0.90 and 0.99. Dashed horizontal lines
are the corresponding equilibria s/(2-s).
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

S_MARKERS = (0.0, 0.20, 0.50, 0.80, 0.95, 1.0)
S_CURVES = (0.20, 0.50, 0.90, 0.99)
N_GEN = 16


def equilibrium_f(s):
    return s / (2.0 - s)


def assert_svg(path):
    text = open(path, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "dc:date" in text:
        raise SystemExit("SVG still contains dc:date")
    print("svg dc:date absent")


def save_figure(fig, path):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)
    assert_svg(path + ".svg")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig02_5_selfing_fis_equilibrium"
    plt.rcParams["font.size"] = 7
    plt.rcParams["axes.labelsize"] = 8
    plt.rcParams["xtick.labelsize"] = 7
    plt.rcParams["ytick.labelsize"] = 7
    plt.rcParams["legend.fontsize"] = 7

    print("Figure 2.5 partial-selfing equilibrium")
    for s in S_MARKERS:
        print("  s = %.2f  F_eq = %.6f" % (s, equilibrium_f(s)))

    fig = plt.figure(figsize=(183 * bs.MM, 98 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.20, 0.38, 0.70])
    ax_b = fig.add_axes([0.58, 0.20, 0.38, 0.70])

    s_grid = np.linspace(0.0, 1.0, 401)
    f_grid = equilibrium_f(s_grid)
    ax_a.plot(s_grid, f_grid, color=bs.BLUE, lw=1.5, zorder=2)
    for s in S_MARKERS:
        f = equilibrium_f(s)
        ax_a.scatter([s], [f], s=28, color=bs.ORANGE, edgecolor="#222222",
                     linewidth=0.4, zorder=3)
        # Keep labels inside the axes and clear of the spines.
        if s == 0.0:
            ax_a.text(0.05, 0.08, "0.000", ha="left", va="bottom",
                      fontsize=7, color="#000000")
        elif s <= 0.50:
            ax_a.text(s, f + 0.055, "%.3f" % f, ha="center", va="bottom",
                      fontsize=7, color="#000000")
        elif s == 0.80:
            ax_a.text(s - 0.06, f + 0.02, "%.3f" % f, ha="right", va="bottom",
                      fontsize=7, color="#000000")
        elif s == 0.95:
            ax_a.text(0.78, 0.78, "0.905", ha="right", va="center",
                      fontsize=7, color="#000000")
        else:
            ax_a.text(0.78, 0.97, "1.000", ha="right", va="center",
                      fontsize=7, color="#000000")

    ax_a.set_xlim(-0.03, 1.05)
    ax_a.set_ylim(-0.04, 1.08)
    ax_a.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xlabel("Selfing rate s")
    ax_a.set_ylabel("Equilibrium FIS = s/(2-s)")
    ax_a.text(-0.02, 1.02, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom", ha="left")

    colors = [bs.BLUE, bs.ORANGE, bs.GREEN, bs.RED]
    gens = np.arange(N_GEN + 1)
    for s, color in zip(S_CURVES, colors):
        f = np.empty(N_GEN + 1)
        f[0] = 0.0
        for t in range(N_GEN):
            f[t + 1] = 0.5 * s * (1.0 + f[t])
        feq = equilibrium_f(s)
        ax_b.plot(gens, f, color=color, lw=1.3, marker="o", ms=3.0,
                  label="s = %.2f" % s)
        ax_b.axhline(feq, color=color, lw=0.7, ls="--", zorder=1)
        print("  s = %.2f  F after %d generations = %.6f  F_eq = %.6f"
              % (s, N_GEN, f[-1], feq))
        print("    trajectory:", " ".join("%.4f" % v for v in f[:6]), "...")

    ax_b.set_xlim(-0.5, N_GEN + 0.5)
    ax_b.set_ylim(-0.04, 1.06)
    ax_b.set_xticks(list(range(0, N_GEN + 1, 2)))
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.set_xlabel("Generation")
    ax_b.set_ylabel("FIS")
    ax_b.legend(loc="upper center", bbox_to_anchor=(0.50, -0.18), ncol=4,
                frameon=False, fontsize=7, handlelength=1.4, columnspacing=0.8)
    ax_b.text(-0.02, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom", ha="left")

    save_figure(fig, os.path.join(out, "fig02_5_selfing_fis_equilibrium"))


if __name__ == "__main__":
    main()
