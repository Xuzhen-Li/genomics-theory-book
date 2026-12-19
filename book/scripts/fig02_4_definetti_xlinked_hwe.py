"""Figure 2.4: De Finetti diagram of Hardy–Weinberg departures, and X-linked convergence.

Usage: python -B fig02_4_definetti_xlinked_hwe.py OUTDIR
Seed 20261126. Panel (a) is a ternary plot of genotype frequencies with the
Hardy–Weinberg parabola and constant-FIS curves. Panel (b) is the deterministic
X-linked recursion after unequal starting allele frequencies in the two sexes.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
rng = np.random.default_rng(20261126)
_ = rng.random()  # documents the fixed seed used by this script

SQRT3_2 = np.sqrt(3.0) / 2.0


def ternary_xy(p_AA, p_Aa, p_aa):
    """Map genotype frequencies to Cartesian coordinates.

    Vertices: AA at (0, 0), aa at (1, 0), Aa at (0.5, sqrt(3)/2).
    """
    x = p_aa + 0.5 * p_Aa
    y = SQRT3_2 * p_Aa
    return x, y


def genotype_freq(p, F):
    """Diploid genotype frequencies with inbreeding coefficient F."""
    p_Aa = 2.0 * p * (1.0 - p) * (1.0 - F)
    p_AA = p * p + F * p * (1.0 - p)
    p_aa = (1.0 - p) ** 2 + F * p * (1.0 - p)
    return p_AA, p_Aa, p_aa


fig = plt.figure(figsize=(183 * bs.MM, 102 * bs.MM))
ax_a = fig.add_axes([0.035, 0.20, 0.45, 0.72])
ax_b = fig.add_axes([0.60, 0.28, 0.36, 0.62])

# ----- Panel (a): de Finetti diagram -----
tri = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, SQRT3_2]])
ax_a.add_patch(Polygon(tri, closed=True, facecolor="#F7F7F7",
                       edgecolor="#333333", lw=0.7, zorder=0))

p_grid = np.linspace(0.001, 0.999, 400)


def curve_xy(F):
    xs, ys = [], []
    for p in p_grid:
        p_AA, p_Aa, p_aa = genotype_freq(p, F)
        x, y = ternary_xy(p_AA, p_Aa, p_aa)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


xh, yh = curve_xy(0.0)
x_pos, y_pos = curve_xy(0.50)
x_neg, y_neg = curve_xy(-0.40)
ax_a.fill(np.concatenate([x_pos, xh[::-1]]), np.concatenate([y_pos, yh[::-1]]),
          color=bs.BLUE_BG, lw=0, zorder=1)
ax_a.fill(np.concatenate([x_neg, xh[::-1]]), np.concatenate([y_neg, yh[::-1]]),
          color=bs.RED_BG, lw=0, zorder=1)

for F, color, ls, lw in (
    (0.40, bs.BLUE, "--", 1.0),
    (0.0, "#000000", "-", 1.4),
    (-0.35, bs.RED, "--", 1.0),
):
    xs, ys = curve_xy(F)
    ax_a.plot(xs, ys, color=color, ls=ls, lw=lw, zorder=3)

# Illustrative points.
for p, F, color, marker in (
    (0.50, 0.00, "#333333", "o"),
    (0.50, 0.40, bs.BLUE, "s"),
    (0.28, -0.35, bs.RED, "D"),
):
    p_AA, p_Aa, p_aa = genotype_freq(p, F)
    x, y = ternary_xy(p_AA, p_Aa, p_aa)
    ax_a.scatter([x], [y], s=26, marker=marker, facecolor=color,
                 edgecolor="#222222", linewidth=0.4, zorder=4)

# Wahlund mixture of two HWE demes at p = 0.20 and p = 0.80.
g1 = genotype_freq(0.20, 0.0)
g2 = genotype_freq(0.80, 0.0)
p_AA = 0.5 * (g1[0] + g2[0])
p_Aa = 0.5 * (g1[1] + g2[1])
p_aa = 0.5 * (g1[2] + g2[2])
xw, yw = ternary_xy(p_AA, p_Aa, p_aa)
ax_a.scatter([xw], [yw], s=30, marker="^", facecolor=bs.GREEN,
             edgecolor="#222222", linewidth=0.4, zorder=4)

ax_a.set_xlim(-0.10, 1.10)
ax_a.set_ylim(-0.02, SQRT3_2 + 0.12)
ax_a.set_aspect("equal")
ax_a.axis("off")
ax_a.set_xticks([])
ax_a.set_yticks([])
ax_a.text(0.00, -0.005, "AA", ha="center", va="top", fontsize=8)
ax_a.text(1.00, -0.005, "aa", ha="center", va="top", fontsize=8)
ax_a.text(0.50, SQRT3_2 + 0.028, "Aa", ha="center", va="bottom", fontsize=8)
ax_a.text(0.50, 0.705, r"$F_{IS}<0$", ha="center", va="center", fontsize=7, color="#B0201C")
ax_a.text(0.50, 0.485, "HWE", ha="center", va="center", fontsize=7, color="#000000")
ax_a.text(0.50, 0.175, r"$F_{IS}>0$", ha="center", va="center", fontsize=7, color="#155480")
ax_a.text(0.00, 1.03, "(a)", transform=ax_a.transAxes, fontsize=9,
          fontweight="bold", ha="left", va="bottom")

legend_items = [
    Line2D([0], [0], color="#000000", lw=1.4, label="HWE parabola"),
    Line2D([0], [0], color=bs.BLUE, lw=1.0, ls="--", label=r"$F_{IS}=0.40$"),
    Line2D([0], [0], color=bs.RED, lw=1.0, ls="--", label=r"$F_{IS}=-0.35$"),
    Line2D([0], [0], marker="^", color="none", markerfacecolor=bs.GREEN,
           markeredgecolor="#222222", markersize=5.5, label="Wahlund mix"),
]
ax_a.legend(handles=legend_items, loc="upper center", bbox_to_anchor=(0.50, -0.04),
            ncol=2, frameon=False, handlelength=1.6, columnspacing=0.8,
            borderaxespad=0.0, fontsize=6.5)

# ----- Panel (b): X-linked oscillatory convergence -----
n_gen = 10
p_f = np.empty(n_gen + 1)
p_m = np.empty(n_gen + 1)
het_obs = np.full(n_gen + 1, np.nan)
het_hwe = np.empty(n_gen + 1)
p_f[0], p_m[0] = 0.15, 0.85
het_hwe[0] = 2.0 * p_f[0] * (1.0 - p_f[0])
for t in range(n_gen):
    het_obs[t + 1] = p_f[t] * (1.0 - p_m[t]) + p_m[t] * (1.0 - p_f[t])
    p_m[t + 1] = p_f[t]
    p_f[t + 1] = 0.5 * (p_f[t] + p_m[t])
    het_hwe[t + 1] = 2.0 * p_f[t + 1] * (1.0 - p_f[t + 1])

gens = np.arange(n_gen + 1)
ax_b.plot(gens, p_f, color=bs.BLUE, lw=1.3, marker="o", ms=3.4, label="Female allele freq.")
ax_b.plot(gens, p_m, color=bs.ORANGE, lw=1.3, marker="s", ms=3.4, label="Male allele freq.")
ax_b.plot(gens[1:], het_obs[1:], color=bs.RED, lw=1.2, marker="D", ms=3.1,
          label="Female heterozygosity")
ax_b.plot(gens[1:], het_hwe[1:], color="#333333", lw=1.0, ls="--",
          label=r"HWE $2pq$ in females")
ax_b.set_xlim(-0.3, n_gen + 0.3)
ax_b.set_ylim(0.0, 1.0)
ax_b.set_xticks(range(0, n_gen + 1, 2))
ax_b.set_xlabel("Generation")
ax_b.set_ylabel("Frequency")
ax_b.legend(loc="upper right", frameon=False, fontsize=6.5, handlelength=1.5)
ax_b.text(-0.12, 1.04, "(b)", transform=ax_b.transAxes, fontsize=9,
          fontweight="bold", ha="left", va="bottom")

bs.save(fig, os.path.join(out, "fig02_4_definetti_xlinked_hwe"))
