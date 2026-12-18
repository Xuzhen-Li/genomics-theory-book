"""Chapter 38 figures: ABC(E) floral organ identity model, floral quartet model, and deep angiosperm phylogeny.

Usage: python -B ch38_floral_abc_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig38_1 (ABC(E) model),
fig38_2 (floral quartet model), fig38_4 (deep angiosperm phylogeny).
Figure 38.3 is a published figure and is not drawn by this script.
All three figures are schematics drawn for this book with illustrative layouts. Not empirical data.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle, Circle
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()


def arrow(ax, p, q, pa=None, pb=None, color=None, rad=0.0, style="-|>", lw=0.9, z=5, ms=8):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle=style, mutation_scale=ms, color=color or bs.GREY_TXT,
        lw=lw, connectionstyle="arc3,rad=%s" % rad, patchA=pa, patchB=pb,
        shrinkA=1 if pa is not None else 0, shrinkB=1 if pb is not None else 0,
        zorder=z,
    ))


# ---------------------------------------------------------------- Figure 38.1
fig = plt.figure(figsize=(160 * bs.MM, 80 * bs.MM))
a1 = fig.add_axes([0.02, 0.05, 0.47, 0.84])
a2 = fig.add_axes([0.52, 0.05, 0.46, 0.84])

for ax in (a1, a2):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])

a1.set_title(r"Wild-type ABC(E) domains in $\mathit{A.\ thaliana}$", fontsize=8, pad=2)

# Four concentric whorl columns (W1..W4)
wx = [1.4, 3.6, 5.8, 8.0]
ww = 1.9
whorls = ["W1\nSepal", "W2\nPetal", "W3\nStamen", "W4\nCarpel"]
wcols = ["#E2F0D9", "#FFF2CC", "#FCE4D6", "#D9E1F2"]
for x, lab, fc in zip(wx, whorls, wcols):
    a1.add_patch(Rectangle((x, 7.6), ww, 1.55, fc=fc, ec="#333333", lw=0.6, zorder=2))
    a1.text(x + ww / 2, 8.38, lab, ha="center", va="center", fontsize=6.5, color="#111111", zorder=3)

# Class A (W1-W2), Class C (W3-W4), Class B (W2-W3), Class E (W1-W4)
a1.add_patch(Rectangle((1.4, 5.75), 4.1, 1.15, fc="#DDF2EC", ec=bs.GREEN_TXT, lw=0.8, zorder=2))
a1.text(3.45, 6.32, r"A ($\mathit{AP1}$, $\mathit{AP2}$)", ha="center", va="center", fontsize=6.5, color=bs.GREEN_TXT, zorder=3)

a1.add_patch(Rectangle((5.8, 5.75), 4.1, 1.15, fc=bs.RED_BG, ec=bs.RED, lw=0.8, zorder=2))
a1.text(7.85, 6.32, r"C ($\mathit{AG}$)", ha="center", va="center", fontsize=6.5, color=bs.RED, zorder=3)

# Mutual antagonism bar between A and C
a1.plot([5.53, 5.77], [6.32, 6.32], color="#222222", lw=0.9, zorder=4)
a1.plot([5.53, 5.53], [6.14, 6.50], color="#222222", lw=0.9, zorder=4)
a1.plot([5.77, 5.77], [6.14, 6.50], color="#222222", lw=0.9, zorder=4)
a1.text(5.65, 7.12, "antagonism", ha="center", va="bottom", fontsize=6.0, color="#333333")

a1.add_patch(Rectangle((3.6, 4.15), 4.1, 1.15, fc="#FCEAD7", ec=bs.ORANGE_TXT, lw=0.8, zorder=2))
a1.text(5.65, 4.72, r"B ($\mathit{AP3}$, $\mathit{PI}$)", ha="center", va="center", fontsize=6.5, color=bs.ORANGE_TXT, zorder=3)

a1.add_patch(Rectangle((1.4, 2.55), 8.5, 1.15, fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, zorder=2))
a1.text(5.65, 3.12, r"E ($\mathit{SEP1\text{–}4}$)", ha="center", va="center", fontsize=6.5, color=bs.BLUE, zorder=3)

# Combinatorial summary row
combos = ["A + E", "A + B + E", "B + C + E", "C + E"]
for x, ctxt in zip(wx, combos):
    a1.text(x + ww / 2, 1.65, ctxt, ha="center", va="center", fontsize=6.5, color="#222222", fontweight="bold")
a1.text(5.65, 0.75, "Whorl identity set by overlapping gene classes", ha="center", va="center", fontsize=6.2, color="#444444")

# Panel (b): Homeotic mutant conversions table
a2.set_title("Homeotic mutant organ conversions", fontsize=8, pad=2)
cols_x = [0.2, 2.5, 4.35, 6.2, 8.05]
col_w = [2.2, 1.75, 1.75, 1.75, 1.75]
headers = ["Genotype", "W1", "W2", "W3", "W4"]
for x, w, h in zip(cols_x, col_w, headers):
    a2.add_patch(Rectangle((x, 8.15), w, 0.95, fc="#EAEAEA", ec="#333333", lw=0.6, zorder=2))
    a2.text(x + w / 2, 8.62, h, ha="center", va="center", fontsize=6.5, fontweight="bold", zorder=3)

rows = [
    ("Wild type", ["Sepal", "Petal", "Stamen", "Carpel"], [False, False, False, False]),
    (r"$\mathit{ap2}$ (A-)", ["Carpel*", "Stamen", "Stamen", "Carpel"], [True, True, False, False]),
    (r"$\mathit{ap3}$ / $\mathit{pi}$ (B-)", ["Sepal", "Sepal", "Carpel", "Carpel"], [False, True, True, False]),
    (r"$\mathit{ag}$ (C-)", ["Sepal", "Petal", "Petal", "Sepal*"], [False, False, True, True]),
    (r"$\mathit{sep1\text{–}4}$ (E-)", ["Leaf", "Leaf", "Leaf", "Leaf"], [True, True, True, True]),
]
organ_fc = {
    "Sepal": "#E2F0D9", "Sepal*": "#E2F0D9",
    "Petal": "#FFF2CC",
    "Stamen": "#FCE4D6",
    "Carpel": "#D9E1F2", "Carpel*": "#D9E1F2",
    "Leaf": "#E5E5E5",
}
for r_i, (geno, orgs, conv) in enumerate(rows):
    y = 6.75 - r_i * 1.32
    a2.add_patch(Rectangle((cols_x[0], y), col_w[0], 1.15, fc="#FFFFFF", ec="#555555", lw=0.5, zorder=2))
    a2.text(cols_x[0] + col_w[0] / 2, y + 0.575, geno, ha="center", va="center", fontsize=6.2, zorder=3)
    for j, (org, is_c) in enumerate(zip(orgs, conv)):
        x, w = cols_x[j + 1], col_w[j + 1]
        ec = bs.RED if is_c else "#666666"
        lw = 1.0 if is_c else 0.5
        a2.add_patch(Rectangle((x, y), w, 1.15, fc=organ_fc[org], ec=ec, lw=lw, zorder=2))
        a2.text(x + w / 2, y + 0.575, org, ha="center", va="center", fontsize=6.2,
                fontweight="bold" if is_c else "normal", color="#111111", zorder=3)

a2.text(5.0, 0.72, "Red outline: homeotic conversion. *Carpel/leaf in W1 (ap2); new flower in W4 (ag).",
        ha="center", va="center", fontsize=6.0, color="#444444")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig38_1_abc_model_floral_organs"))

# ---------------------------------------------------------------- Figure 38.2
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
b1 = fig.add_axes([0.02, 0.05, 0.48, 0.84])
b2 = fig.add_axes([0.52, 0.05, 0.46, 0.84])
for ax in (b1, b2):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])

b1.set_title("MIKC-type MADS tetramer looping DNA", fontsize=8, pad=2)

# Top strip: MIKC domain architecture
doms = [("M", 1.3, bs.BLUE_BG, bs.BLUE, "DNA"), ("I", 0.9, "#EFEFEF", "#444444", "dimer"),
        ("K", 1.8, "#FCEAD7", bs.ORANGE_TXT, "tetramer"), ("C", 1.4, "#DDF2EC", bs.GREEN_TXT, "transact.")]
dx = 2.3
b1.text(0.3, 8.75, "MIKC:", ha="left", va="center", fontsize=6.5, fontweight="bold")
for dlab, dw, fc, ec, sub in doms:
    b1.add_patch(Rectangle((dx, 8.38), dw, 0.72, fc=fc, ec=ec, lw=0.7, zorder=2))
    b1.text(dx + dw / 2, 8.74, dlab, ha="center", va="center", fontsize=6.5, fontweight="bold", color=ec, zorder=3)
    b1.text(dx + dw / 2, 7.98, sub, ha="center", va="center", fontsize=6.0, color="#444444")
    dx += dw + 0.12

# DNA loop between two CArG-boxes
t = np.linspace(np.pi, 0, 120)
lx, ly = 5.0 + 2.35 * np.cos(t), 2.5 + 2.1 * np.sin(t)
b1.plot([0.5, 2.65], [2.5, 2.5], color="#333333", lw=1.3, zorder=1)
b1.plot(lx, ly, color="#333333", lw=1.3, zorder=1)
b1.plot([7.35, 9.5], [2.5, 2.5], color="#333333", lw=1.3, zorder=1)

# CArG-box motifs
for cx in (2.65, 7.35):
    b1.add_patch(Rectangle((cx - 0.85, 2.12), 1.7, 0.76, fc=bs.ORANGE, ec="#333333", lw=0.6, zorder=2))
    b1.text(cx, 2.5, "CArG-box", ha="center", va="center", fontsize=6.0, color="#000000", zorder=3)
b1.text(5.0, 1.45, "CC(A/T)6GG motifs separated by intervening DNA", ha="center", va="center", fontsize=6.0, color="#444444")
b1.text(5.0, 3.45, "DNA loop", ha="center", va="center", fontsize=6.5, color="#333333")

# Two dimers bridged via K-domain SEP3 hub
p1 = FancyBboxPatch((1.95, 5.15), 2.2, 1.15, boxstyle="round,pad=0.12", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, zorder=3)
p2 = FancyBboxPatch((5.85, 5.15), 2.2, 1.15, boxstyle="round,pad=0.12", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, zorder=3)
b1.add_patch(p1)
b1.add_patch(p2)
b1.text(3.05, 5.72, "MADS dimer 1\n(incl. SEP3)", ha="center", va="center", fontsize=6.2, color=bs.BLUE, zorder=4)
b1.text(6.95, 5.72, "MADS dimer 2\n(incl. SEP3)", ha="center", va="center", fontsize=6.2, color=bs.BLUE, zorder=4)

# K-domain leucine-zipper bridge between dimers
b1.plot([4.27, 5.73], [5.72, 5.72], color=bs.ORANGE_TXT, lw=2.0, ls="--", zorder=4)
b1.text(5.0, 6.72, "K-domain hub\n(SEP3)", ha="center", va="center", fontsize=6.0, color=bs.ORANGE_TXT)
# DNA-binding links from dimers down to CArG-boxes
b1.plot([2.65, 2.85], [2.92, 5.03], color=bs.BLUE, lw=1.0, ls=":", zorder=2)
b1.plot([7.35, 7.15], [2.92, 5.03], color=bs.BLUE, lw=1.0, ls=":", zorder=2)

# Panel (b): Stamen-specifying quartet (AP3, PI, AG, SEP3) + chromatin cofactors
b2.set_title("Stamen-specifying floral quartet (B + C + E)", fontsize=8, pad=2)
b2.plot([0.6, 9.4], [2.0, 2.0], color="#333333", lw=1.3, zorder=1)
for cx in (2.9, 7.1):
    b2.add_patch(Rectangle((cx - 0.85, 1.62), 1.7, 0.76, fc=bs.ORANGE, ec="#333333", lw=0.6, zorder=2))
    b2.text(cx, 2.0, "CArG-box", ha="center", va="center", fontsize=6.0, color="#000000", zorder=3)

# Four subunits of stamen quartet
subunits = [
    (2.15, 4.45, "AP3\n(B)", "#FCEAD7", bs.ORANGE_TXT),
    (3.65, 4.45, "PI\n(B)", "#FCEAD7", bs.ORANGE_TXT),
    (6.35, 4.45, "AG\n(C)", bs.RED_BG, bs.RED),
    (7.85, 4.45, "SEP3\n(E)", bs.BLUE_BG, bs.BLUE),
]
for sx, sy, lab, fc, ec in subunits:
    b2.add_patch(Circle((sx, sy), 0.72, fc=fc, ec=ec, lw=0.9, zorder=3))
    b2.text(sx, sy, lab, ha="center", va="center", fontsize=6.2, fontweight="bold", color=ec, zorder=4)

# Contacts to DNA
b2.plot([2.9, 2.9], [2.42, 3.72], color="#444444", lw=0.9, ls=":", zorder=2)
b2.plot([7.1, 7.1], [2.42, 3.72], color="#444444", lw=0.9, ls=":", zorder=2)
# Tetramerisation link between dimers
b2.plot([4.38, 5.62], [4.45, 4.45], color=bs.BLUE, lw=1.6, ls="--", zorder=3)
b2.text(5.0, 3.75, "tetramer", ha="center", va="center", fontsize=6.0, color=bs.BLUE)

# Chromatin-remodelling cofactors box above
cof = FancyBboxPatch((1.6, 7.05), 6.8, 1.35, boxstyle="round,pad=0.14", fc="#DDF2EC", ec=bs.GREEN_TXT, lw=0.8, zorder=3)
b2.add_patch(cof)
b2.text(5.0, 7.72, "Chromatin-remodelling cofactors\n(e.g. SWI/SNF ATPases, histone modifiers)",
        ha="center", va="center", fontsize=6.2, color=bs.GREEN_TXT, zorder=4)
arrow(b2, (5.0, 5.35), (5.0, 6.92), color=bs.GREEN_TXT, lw=1.0, ms=8)
b2.text(5.0, 0.75, "Target floral organ-identity genes activated or repressed",
        ha="center", va="center", fontsize=6.2, color="#444444")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig38_2_floral_quartet_model"))

# ---------------------------------------------------------------- Figure 38.4
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
c = fig.add_axes([0.02, 0.04, 0.96, 0.86])
c.set_xlim(0, 10)
c.set_ylim(-0.6, 10.1)
c.axis("off")
c.set_xticks([])
c.set_yticks([])
c.set_title("Deep angiosperm phylogeny, early-diverging ANA grade and genome duplications", fontsize=8, pad=4)

# Root and early-diverging ANA grade
c.plot([0.35, 2.25], [5.2, 5.2], color="#222222", lw=1.4)
c.plot([2.25, 2.25], [4.4, 9.0], color="#222222", lw=1.3)
c.plot([2.25, 6.2], [9.0, 9.0], color=bs.ORANGE_TXT, lw=1.5)
c.text(6.35, 9.0, "Amborellales", ha="left", va="center", fontsize=7.0, color=bs.ORANGE_TXT)

c.plot([2.25, 3.0], [4.4, 4.4], color="#222222", lw=1.3)
c.plot([3.0, 3.0], [3.85, 7.75], color="#222222", lw=1.3)
c.plot([3.0, 6.2], [7.75, 7.75], color=bs.ORANGE_TXT, lw=1.5)
c.text(6.35, 7.75, "Nymphaeales", ha="left", va="center", fontsize=7.0, color=bs.ORANGE_TXT)

c.plot([3.0, 3.8], [3.85, 3.85], color="#222222", lw=1.3)
c.plot([3.8, 3.8], [2.95, 6.5], color="#222222", lw=1.3)
c.plot([3.8, 6.2], [6.5, 6.5], color=bs.ORANGE_TXT, lw=1.5)
c.text(6.35, 6.5, "Austrobaileyales", ha="left", va="center", fontsize=7.0, color=bs.ORANGE_TXT)

# Rapid Mesangiospermae radiation (five major lineages)
c.plot([3.8, 4.65], [2.95, 2.95], color="#222222", lw=1.3)
c.plot([4.65, 4.65], [1.15, 5.15], color=bs.BLUE, lw=1.3)
mesang = [
    (5.15, "Chloranthales", False),
    (4.15, "Magnoliids", False),
    (3.15, "Monocots", False),
    (2.15, "Ceratophyllales", False),
    (1.15, "Eudicots (incl. Pentapetalae)", True),
]
for y, lab, bold in mesang:
    c.plot([4.65, 6.2], [y, y], color=bs.BLUE, lw=1.4)
    c.text(6.35, y, lab, ha="left", va="center", fontsize=7.0,
           color=bs.BLUE, fontweight="bold" if bold else "normal")

# WGD / WGT markers (strictly clear of all branch lines)
c.plot([1.1], [5.2], marker="D", ms=6.0, color=bs.RED, mec="#222222", mew=0.6, zorder=4)
c.text(1.1, 5.85, "Angiosperm WGD\n(epsilon, before crown)", ha="center", va="bottom",
       fontsize=6.0, color=bs.RED, fontweight="bold")

c.plot([5.45], [1.15], marker="D", ms=6.0, color=bs.GREEN_TXT, mec="#222222", mew=0.6, zorder=4)
c.text(5.45, 0.72, "gamma WGT\n(Pentapetalae)", ha="center", va="top",
       fontsize=6.0, color=bs.GREEN_TXT, fontweight="bold")

# Bracket for ANA grade and Mesangiosperms
c.plot([8.9, 9.05, 9.05, 8.9], [6.35, 6.35, 9.15, 9.15], color=bs.ORANGE_TXT, lw=1.0)
c.text(9.15, 7.75, "ANA\ngrade", ha="left", va="center", fontsize=6.6, color=bs.ORANGE_TXT, fontweight="bold")
c.plot([8.9, 9.05, 9.05, 8.9], [1.0, 1.0, 5.3, 5.3], color=bs.BLUE, lw=1.0)
c.text(9.15, 3.15, "Mesangio-\nsperms", ha="left", va="center", fontsize=6.6, color=bs.BLUE, fontweight="bold")

# Annotations
c.text(4.85, 5.55, "rapid mesangiosperm\ndiversification", ha="center", va="bottom", fontsize=6.1, color="#444444")
c.text(0.35, 4.65, "Seed plant\noutgroup", ha="left", va="top", fontsize=6.0, color="#444444")

bs.save(fig, os.path.join(out, "fig38_4_angiosperm_phylogeny"))
