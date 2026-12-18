"""Chapter 41 figures: sign epistasis and mutational paths, diminishing-returns epistasis, and long-term experimental fitness trajectories.

Usage: python -B ch41_fitness_landscapes_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig41_1 (sign epistasis and paths),
fig41_2 (diminishing-returns epistasis), fig41_4 (long-term experimental fitness trajectories).
Figure 41.3 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not empirical data.
Seed 20261126 throughout.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
SEED = 20261126


def arrow(ax, p, q, color=None, rad=0.0, style="-|>", lw=1.0, ls="-", z=4, ms=8):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle=style, mutation_scale=ms, color=color or bs.GREY_TXT,
        lw=lw, linestyle=ls, connectionstyle="arc3,rad=%s" % rad,
        shrinkA=0, shrinkB=0, zorder=z,
    ))


# ---------------------------------------------------------------- Figure 41.1
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
a1 = fig.add_axes([0.09, 0.17, 0.39, 0.69])
a2 = fig.add_axes([0.515, 0.06, 0.475, 0.82])

# Panel (a): Accessible vs inaccessible direct paths (additive vs 5-mutation beta-lactamase: 18/120 accessible, 102/120 blocked)
cats = ["Additive\nlandscape\n(5! = 120)", "beta-lactamase\n(5 mutations,\n102/120 blocked)"]
acc = [120, 18]
blk = [0, 102]
x = np.arange(len(cats))
w = 0.48
a1.bar(x, acc, width=w, color=bs.BLUE, label="accessible direct paths")
a1.bar(x, blk, width=w, bottom=acc, color=bs.RED, alpha=0.80, label="blocked by sign epistasis")
a1.text(0, 123, "120 accessible", ha="center", va="bottom", fontsize=6.2, color=bs.BLUE, fontweight="bold")
a1.text(1, 123, "18 acc.\n102 blocked", ha="center", va="bottom", fontsize=6.0, color="#B0201C", fontweight="bold")
a1.set_xlim(-0.55, 1.55)
a1.set_xticks(x)
a1.set_xticklabels(cats, fontsize=6.5)
a1.set_ylim(0, 195)
a1.set_ylabel("Number of direct paths (5!)")
a1.set_title("Direct paths under sign epistasis", fontsize=8)
a1.legend(frameon=False, fontsize=6.2, loc="upper right")

# Panel (b): Extra-dimensional bypass in 3-locus binary space.
# Genotype bits are (locus A, locus B, locus C). Every genotype appears once with one fitness.
# Blocked direct route to 110: 000 -> (+A) 100 (valley, w = 0.7) -> (+B) 110.
# Accessible bypass using locus C: 000 -> (+C) 001 -> (+A) 101 -> (+B) 111 -> (-C) 110 (w = 2.2).
a2.set_xlim(0, 10)
a2.set_ylim(0, 10)
a2.axis("off")
a2.set_xticks([])
a2.set_yticks([])
a2.set_title("Extra-dimensional bypass of a fitness valley", fontsize=8, pad=2)

BW, BH = 1.70, 1.50
nodes = {
    "000": (0.95, 5.0, "w = 1.0", "#F2F2F2", "#444444", "#222222"),
    "100": (3.20, 2.1, "w = 0.7", "#FBEFEF", "#B0201C", "#B0201C"),
    "001": (3.30, 7.7, "w = 1.3", "#EEF3FA", bs.BLUE, bs.BLUE),
    "101": (5.85, 7.7, "w = 1.7", "#EEF3FA", bs.BLUE, bs.BLUE),
    "111": (8.40, 7.7, "w = 1.9", "#EEF3FA", bs.BLUE, bs.BLUE),
    "110": (8.40, 3.9, "w = 2.2", "#EDF8F4", bs.GREEN_TXT, bs.GREEN_TXT),
}
for g, (nx, ny, wtxt, fc, ec, tc) in nodes.items():
    a2.add_patch(FancyBboxPatch((nx - BW / 2, ny - BH / 2), BW, BH, boxstyle="round,pad=0.08",
                                fc=fc, ec=ec, lw=1.0, zorder=3))
    a2.text(nx, ny + 0.24, g, ha="center", va="center", fontsize=6.8, fontweight="bold", color=tc, zorder=4)
    a2.text(nx, ny - 0.30, wtxt, ha="center", va="center", fontsize=6.0, color="#333333", zorder=4)


def edge_pts(p, q, gap=0.12):
    """Points where the segment p->q leaves box p and enters box q (box half sizes + pad)."""
    (x0, y0), (x1, y1) = p, q
    hw, hh = BW / 2 + 0.08, BH / 2 + 0.08
    dx, dy = x1 - x0, y1 - y0
    def t_box(dx, dy):
        tx = hw / abs(dx) if dx else float("inf")
        ty = hh / abs(dy) if dy else float("inf")
        return min(tx, ty)
    t = t_box(dx, dy)
    s = (x0 + dx * t + dx / max(abs(dx), abs(dy)) * gap * 0, y0 + dy * t)
    e = (x1 - dx * t, y1 - dy * t)
    return s, e


def link(g0, g1, color, ls="-", lw=1.2):
    p = nodes[g0][:2]
    q = nodes[g1][:2]
    s, e = edge_pts(p, q)
    arrow(a2, s, e, color=color, lw=lw, ls=ls, ms=8)


# Blocked direct route (red dashed)
link("000", "100", "#B0201C", ls="--", lw=1.1)
link("100", "110", "#B0201C", ls="--", lw=1.1)
a2.text(1.55, 2.85, "+mut A\n(valley)", ha="center", va="center", fontsize=6.0, color="#B0201C", fontweight="bold")
a2.text(5.75, 2.45, "+mut B", ha="center", va="center", fontsize=6.0, color="#B0201C", fontweight="bold")

# Accessible extra-dimensional bypass (solid)
link("000", "001", bs.BLUE)
link("001", "101", bs.BLUE)
link("101", "111", bs.BLUE)
link("111", "110", bs.GREEN_TXT)
a2.text(1.35, 7.05, "+mut C", ha="center", va="center", fontsize=6.0, color=bs.BLUE)
a2.text(4.58, 8.85, "+mut A", ha="center", va="center", fontsize=6.0, color=bs.BLUE)
a2.text(7.12, 8.85, "+mut B", ha="center", va="center", fontsize=6.0, color=bs.BLUE)
a2.text(8.15, 5.80, "-mut C\n(loss)", ha="right", va="center", fontsize=6.0, color=bs.GREEN_TXT)

a2.text(3.6, 0.45, "Gain, then loss, of mut C bypasses the valley at 100\n(e.g. 7-site DHFR and 4-site GB1 landscapes)",
        ha="center", va="center", fontsize=6.0, color="#444444")

fig.text(0.012, 0.91, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.91, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig41_1_sign_epistasis_paths"))

# ---------------------------------------------------------------- Figure 41.2
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
b1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
b2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

rng = np.random.default_rng(SEED)
# Panel (a): Selective benefit s vs background fitness w0 (diminishing returns)
w0 = np.linspace(1.0, 1.8, 120)
s_ecoli = 0.22 * np.exp(-2.1 * (w0 - 1.0)) + 0.015
s_eng = 0.30 * np.exp(-2.4 * (w0 - 1.0)) + 0.010
w_pts = np.array([1.02, 1.15, 1.28, 1.42, 1.58, 1.72])
s_pts_e = 0.22 * np.exp(-2.1 * (w_pts - 1.0)) + 0.015 + rng.normal(0, 0.009, len(w_pts))
s_pts_m = 0.30 * np.exp(-2.4 * (w_pts - 1.0)) + 0.010 + rng.normal(0, 0.011, len(w_pts))

b1.plot(w0, s_ecoli, color=bs.BLUE, lw=1.6, label=r"$\mathit{E.\ coli}$ beneficial alleles")
b1.plot(w0, s_eng, color=bs.ORANGE_TXT, lw=1.6, ls="--", label="engineered pathway")
b1.scatter(w_pts, s_pts_e, color=bs.BLUE, s=16, zorder=4)
b1.scatter(w_pts, s_pts_m, color=bs.ORANGE_TXT, marker="^", s=18, zorder=4)
b1.set_xlim(0.95, 1.85)
b1.set_ylim(0, 0.43)
b1.set_xlabel("Genetic background fitness")
b1.set_ylabel("Selective benefit (s)")
b1.set_title("Diminishing returns on fitter backgrounds", fontsize=8)
b1.legend(frameon=False, fontsize=6.2, loc="upper right")

# Panel (b): Replicate yeast populations from lower- vs higher-fitness starting genotypes
gens = np.linspace(0, 500, 100)
for i in range(6):
    y_low = 0.85 + 0.34 * (1 - np.exp(-gens / (145 + rng.normal(0, 18)))) + rng.normal(0, 0.006, len(gens))
    y_hi = 1.08 + 0.14 * (1 - np.exp(-gens / (190 + rng.normal(0, 22)))) + rng.normal(0, 0.005, len(gens))
    b2.plot(gens, y_low, color=bs.BLUE, lw=0.9, alpha=0.65, label="low-fitness founders" if i == 0 else None)
    b2.plot(gens, y_hi, color=bs.ORANGE_TXT, lw=0.9, alpha=0.65, label="high-fitness founders" if i == 0 else None)
b2.set_xlim(0, 500)
b2.set_ylim(0.80, 1.42)
b2.set_xlabel("Generations")
b2.set_ylabel("Relative fitness")
b2.set_title("Faster adaptation from lower fitness", fontsize=8)
b2.legend(frameon=False, fontsize=6.2, loc="upper left")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig41_2_diminishing_returns_epistasis"))

# ---------------------------------------------------------------- Figure 41.4
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
c1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
c2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

rng = np.random.default_rng(SEED + 5)
# Panel (a): Power-law fitness gain without plateau in 12 E. coli LTEE lines over 50k-60k generations
t_k = np.linspace(0, 60, 240)  # thousands of generations
# Power-law w(t) = (1 + b * t)^a (Wiser et al. 2013 form, illustrative)
w_pow = (1.0 + 0.08 * t_k * 1000 * 0.00515) ** 0.095
# Normalize nicely to match ~1.7 at 50k gens
w_pow = 1.0 + 0.72 * ((t_k / 50.0) ** 0.32)
w_hyp = 1.0 + 0.72 * (t_k / (t_k + 8.0))
c1.plot(t_k, w_pow, color=bs.BLUE, lw=1.8, label="power-law (no plateau)")
c1.plot(t_k, w_hyp, color=bs.GREY_TXT, lw=1.2, ls="--", label="hyperbolic (asymptote)")
for _ in range(5):
    t_s = np.linspace(2, 50, 12)
    y_s = 1.0 + 0.72 * ((t_s / 50.0) ** 0.32) + rng.normal(0, 0.025, len(t_s))
    c1.plot(t_s, y_s, color=bs.BLUE, lw=0.6, alpha=0.35)
c1.axvline(50, color=bs.ORANGE_TXT, lw=0.9, ls=":")
c1.text(50.8, 1.08, "50k–60k:\ncoexisting\nclades", ha="left", va="bottom", fontsize=6.0, color=bs.ORANGE_TXT)
c1.set_xlim(0, 62)
c1.set_ylim(0.98, 2.08)
c1.set_xlabel("Generations (thousands)")
c1.set_ylabel("Mean relative fitness")
c1.set_title(r"Power-law gain in $\mathit{E.\ coli}$ LTEE", fontsize=8)
c1.legend(frameon=False, fontsize=6.0, loc="upper left")

# Panel (b): Declining adaptability & parallelism across 205 haploid/diploid yeast lines over 10,000 generations
t_y = np.linspace(0, 10, 120)
w_hap = 1.0 + 0.28 * ((t_y / 10.0) ** 0.42)
w_dip = 1.0 + 0.22 * ((t_y / 10.0) ** 0.45)
c2.plot(t_y, w_hap, color=bs.BLUE, lw=1.7, label="haploid lines")
c2.plot(t_y, w_dip, color=bs.GREEN_TXT, lw=1.7, ls="--", label="diploid lines")
c2.fill_between(t_y, w_hap - 0.028, w_hap + 0.028, color=bs.BLUE, alpha=0.14)
c2.fill_between(t_y, w_dip - 0.024, w_dip + 0.024, color=bs.GREEN, alpha=0.14)
c2.text(5.2, 1.045, "205 lines: declining adaptability\n+ parallel multi-hit genes",
        ha="center", va="bottom", fontsize=6.0, color="#333333")
c2.set_xlim(0, 10.2)
c2.set_xticks([0, 2, 4, 6, 8, 10])
c2.set_ylim(0.98, 1.44)
c2.set_xlabel("Generations (thousands)")
c2.set_ylabel("Relative fitness")
c2.set_title(r"10,000-gen $\mathit{S.\ cerevisiae}$ lines", fontsize=8)
c2.legend(frameon=False, fontsize=6.2, loc="upper left")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig41_4_long_term_fitness_trajectories"))
