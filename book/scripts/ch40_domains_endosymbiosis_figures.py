"""Chapter 40 figures: three- versus two-domain trees of life, endosymbiotic integration, and major evolutionary transitions.

Usage: python -B ch40_domains_endosymbiosis_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig40_1 (three- vs two-domain trees),
fig40_2 (endosymbiotic integration), fig40_3 (major transitions in individuality).
Figure 40.4 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not empirical data.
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
GREEN_BG, ORANGE_BG = "#DDF2EC", "#FCEAD7"


def arrow(ax, p, q, pa=None, pb=None, color=None, rad=0.0, style="-|>", lw=0.9, z=5, ms=8):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle=style, mutation_scale=ms, color=color or bs.GREY_TXT,
        lw=lw, connectionstyle="arc3,rad=%s" % rad, patchA=pa, patchB=pb,
        shrinkA=1 if pa is not None else 0, shrinkB=1 if pb is not None else 0,
        zorder=z,
    ))


# ---------------------------------------------------------------- Figure 40.1
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
a1 = fig.add_axes([0.02, 0.05, 0.48, 0.84])
a2 = fig.add_axes([0.52, 0.05, 0.46, 0.84])
for ax in (a1, a2):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])

a1.set_title("Three-domain vs two-domain topologies", fontsize=8, pad=2)
# Top sub-tree: Three-domain (Woese)
a1.text(0.2, 9.3, "Three domains (monophyletic Archaea)", ha="left", va="center", fontsize=6.5, fontweight="bold")
a1.plot([0.8, 2.2], [7.3, 7.3], color="#222222", lw=1.2)
a1.plot([2.2, 2.2], [6.2, 8.4], color="#222222", lw=1.2)
a1.plot([2.2, 6.2], [8.4, 8.4], color=bs.BLUE, lw=1.3)
a1.text(6.4, 8.4, "Bacteria", ha="left", va="center", fontsize=6.5, color=bs.BLUE, fontweight="bold")
a1.plot([2.2, 3.8], [6.2, 6.2], color="#222222", lw=1.2)
a1.plot([3.8, 3.8], [5.7, 6.9], color="#222222", lw=1.2)
a1.plot([3.8, 6.2], [6.9, 6.9], color=bs.ORANGE_TXT, lw=1.3)
a1.plot([3.8, 6.2], [5.7, 5.7], color=bs.GREEN_TXT, lw=1.3)
a1.text(6.4, 6.9, "Archaea", ha="left", va="center", fontsize=6.5, color=bs.ORANGE_TXT, fontweight="bold")
a1.text(6.4, 5.7, "Eucarya", ha="left", va="center", fontsize=6.5, color=bs.GREEN_TXT, fontweight="bold")

# Divider
a1.plot([0.3, 9.7], [4.95, 4.95], color="#CCCCCC", lw=0.7, ls="--")

# Bottom sub-tree: Two-domain (Eukarya nested within Asgard/TACK Archaea)
a1.text(0.2, 4.45, "Two domains (Eukarya inside Archaea)", ha="left", va="center", fontsize=6.5, fontweight="bold")
a1.plot([0.8, 2.2], [2.4, 2.4], color="#222222", lw=1.2)
a1.plot([2.2, 2.2], [1.4, 3.6], color="#222222", lw=1.2)
a1.plot([2.2, 6.2], [3.6, 3.6], color=bs.BLUE, lw=1.3)
a1.text(6.4, 3.6, "Bacteria", ha="left", va="center", fontsize=6.5, color=bs.BLUE, fontweight="bold")
a1.plot([2.2, 3.6], [1.4, 1.4], color=bs.ORANGE_TXT, lw=1.2)
a1.plot([3.6, 3.6], [1.3, 2.5], color=bs.ORANGE_TXT, lw=1.2)
a1.plot([3.6, 6.2], [2.5, 2.5], color=bs.ORANGE_TXT, lw=1.2)
a1.text(6.4, 2.5, "Other Archaea", ha="left", va="center", fontsize=6.2, color=bs.ORANGE_TXT)
a1.plot([3.6, 4.8], [1.3, 1.3], color=bs.ORANGE_TXT, lw=1.2)
a1.plot([4.8, 4.8], [0.7, 1.75], color=bs.ORANGE_TXT, lw=1.2)
a1.plot([4.8, 6.2], [1.75, 1.75], color=bs.ORANGE_TXT, lw=1.2)
a1.plot([4.8, 6.2], [0.7, 0.7], color=bs.GREEN_TXT, lw=1.3)
a1.text(6.4, 1.75, "TACK / Asgard", ha="left", va="center", fontsize=6.2, color=bs.ORANGE_TXT, fontweight="bold")
a1.text(6.4, 0.7, "Eukarya (core)", ha="left", va="center", fontsize=6.5, color=bs.GREEN_TXT, fontweight="bold")

# Panel (b): Expansion of prokaryotic tree by uncultured lineages (CPR, DPANN, Asgard)
a2.set_title("Uncultured diversity in metagenomic trees", fontsize=8, pad=2)
# Two domain blocks showing cultured vs uncultured radiation
b_box = FancyBboxPatch((0.5, 5.4), 9.0, 3.4, boxstyle="round,pad=0.14", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, zorder=1)
a_box = FancyBboxPatch((0.5, 1.1), 9.0, 3.4, boxstyle="round,pad=0.14", fc=ORANGE_BG, ec=bs.ORANGE_TXT, lw=0.8, zorder=1)
a2.add_patch(b_box)
a2.add_patch(a_box)

a2.text(5.0, 8.35, "Bacteria (GTDB & metagenomic trees)", ha="center", va="center", fontsize=6.8, fontweight="bold", color=bs.BLUE, zorder=2)
a2.add_patch(Rectangle((0.9, 6.0), 4.0, 1.7, fc="#FFFFFF", ec=bs.BLUE, lw=0.6, zorder=2))
a2.text(2.9, 6.85, "Cultured phyla\n(Proteobacteria,\nFirmicutes, etc.)", ha="center", va="center", fontsize=6.0, zorder=3)
a2.add_patch(Rectangle((5.2, 6.0), 3.9, 1.7, fc="#FFFFFF", ec=bs.RED, lw=0.8, ls="--", zorder=2))
a2.text(7.15, 6.85, "Candidate Phyla\nRadiation (CPR /\nPatescibacteria)", ha="center", va="center", fontsize=6.0, color=bs.RED, fontweight="bold", zorder=3)

a2.text(5.0, 4.05, "Archaea (GTDB & metagenomic trees)", ha="center", va="center", fontsize=6.8, fontweight="bold", color=bs.ORANGE_TXT, zorder=2)
a2.add_patch(Rectangle((0.9, 1.65), 2.5, 1.7, fc="#FFFFFF", ec=bs.ORANGE_TXT, lw=0.6, zorder=2))
a2.text(2.15, 2.5, "Cultured\nEury- /\nTACK", ha="center", va="center", fontsize=6.0, zorder=3)
a2.add_patch(Rectangle((3.7, 1.65), 2.5, 1.7, fc="#FFFFFF", ec=bs.RED, lw=0.8, ls="--", zorder=2))
a2.text(4.95, 2.5, "DPANN\nsuper-\nphylum", ha="center", va="center", fontsize=6.0, color=bs.RED, fontweight="bold", zorder=3)
a2.add_patch(Rectangle((6.5, 1.65), 2.6, 1.7, fc="#FFFFFF", ec=bs.GREEN_TXT, lw=0.9, ls="--", zorder=2))
a2.text(7.8, 2.5, "Asgard\n(sister to\nEukarya)", ha="center", va="center", fontsize=6.0, color=bs.GREEN_TXT, fontweight="bold", zorder=3)

a2.text(5.0, 0.45, "Dashed boxes: major lineages discovered mostly from MAGs / SAGs",
        ha="center", va="center", fontsize=6.0, color="#444444")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig40_1_three_vs_two_domains"))

# ---------------------------------------------------------------- Figure 40.2
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
b1 = fig.add_axes([0.02, 0.05, 0.46, 0.84])
b2 = fig.add_axes([0.585, 0.19, 0.39, 0.68])

b1.set_xlim(0, 10)
b1.set_ylim(0, 10)
b1.axis("off")
b1.set_xticks([])
b1.set_yticks([])
b1.set_title("From bacterial symbiont to organelle", fontsize=8, pad=2)

steps = [
    (8.1, "1. Free-living bacterial ancestor", "Alphaproteobacterium / Cyanobacterium", "#F2F2F2", "#444444"),
    (6.0, "2. Endosymbiosis & metabolite exchange", "Host uptake; membrane transporters evolve", ORANGE_BG, bs.ORANGE_TXT),
    (3.9, "3. Genome reduction & EGT / HGT", "Genes lost or transferred to host nucleus", bs.BLUE_BG, bs.BLUE),
    (1.8, "4. Protein import & host control", "Transit peptides; TIM/TOM or TIC/TOC", GREEN_BG, bs.GREEN_TXT),
]
patches = []
for y, t1, t2, fc, ec in steps:
    p = FancyBboxPatch((0.6, y - 0.72), 8.8, 1.44, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=0.8, zorder=2)
    b1.add_patch(p)
    patches.append(p)
    b1.text(5.0, y + 0.24, t1, ha="center", va="center", fontsize=6.4, fontweight="bold", color=ec, zorder=3)
    b1.text(5.0, y - 0.28, t2, ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)
for i in range(3):
    y0 = steps[i][0] - 0.84
    y1 = steps[i + 1][0] + 0.84
    arrow(b1, (5.0, y0), (5.0, y1), color="#333333", lw=0.9, ms=7)

# Panel (b): Illustrative comparison of retained organelle genes vs nuclear-encoded imported proteins
# Paulinella chromatophora (~100 Ma): 867 protein-coding genes, ~450 imported proteins (caption exact numbers!)
# Ancient plastids (e.g. land plants): ~80-120 genes, ~2000-3000 imported proteins (illustrative: 100 / 2200)
# Ancient mitochondria (e.g. animals/plants): ~13-65 genes, ~1000-1500 imported proteins (illustrative: 40 / 1200)
orgs = ["Ancient\nmitochondria", "Ancient\nplastids", r"$\mathit{P.\ chromatophora}$" + "\n(~100 Ma)"]
retained = [40, 100, 867]
imported = [1200, 2200, 450]
x = np.arange(len(orgs))
w = 0.36
b2.bar(x - w / 2, retained, width=w, color=bs.ORANGE, label="organelle-encoded genes")
b2.bar(x + w / 2, imported, width=w, color=bs.BLUE, label="nuclear-encoded imports")
for xi, r_v, i_v in zip(x, retained, imported):
    b2.text(xi - w / 2, r_v + 55, str(r_v), ha="center", va="bottom", fontsize=6.0, color=bs.ORANGE_TXT)
    b2.text(xi + w / 2, i_v + 55, str(i_v), ha="center", va="bottom", fontsize=6.0, color=bs.BLUE)
b2.set_xticks(x)
b2.set_xticklabels(orgs, fontsize=6.5)
b2.set_ylim(0, 3050)
b2.set_ylabel("Protein-coding genes /\nimported proteins")
b2.set_title("Gene retention vs protein import", fontsize=8)
b2.legend(frameon=False, fontsize=6.0, loc="upper right")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig40_2_endosymbiotic_integration"))

# ---------------------------------------------------------------- Figure 40.3
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
c1 = fig.add_axes([0.02, 0.05, 0.48, 0.84])
c2 = fig.add_axes([0.52, 0.05, 0.46, 0.84])
for ax in (c1, c2):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])

c1.set_title("Major Evolutionary Transitions 2.0", fontsize=8, pad=2)
# Three phases across top: Origin -> Maintenance -> Transformation
phases = [
    (1.6, "Origin", "group forms;\ninitial benefit", bs.BLUE_BG, bs.BLUE),
    (5.0, "Maintenance", "cheaters checked;\ncooperation persists", ORANGE_BG, bs.ORANGE_TXT),
    (8.4, "Transformation", "new higher-level\nindividuality", GREEN_BG, bs.GREEN_TXT),
]
for px, ptitle, psub, fc, ec in phases:
    c1.add_patch(FancyBboxPatch((px - 1.32, 6.2), 2.64, 2.55, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=0.8, zorder=2))
    c1.text(px, 8.15, ptitle, ha="center", va="center", fontsize=6.6, fontweight="bold", color=ec, zorder=3)
    c1.text(px, 7.05, psub, ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)
arrow(c1, (3.06, 7.48), (3.54, 7.48), color="#333333", lw=1.0, ms=8)
arrow(c1, (6.46, 7.48), (6.94, 7.48), color="#333333", lw=1.0, ms=8)

# Two pathways below: Fraternal vs Egalitarian
c1.add_patch(FancyBboxPatch((0.4, 3.2), 9.2, 1.9, boxstyle="round,pad=0.10", fc="#F5F8FC", ec=bs.BLUE, lw=0.7, zorder=2))
c1.text(5.0, 4.55, "Fraternal transitions (like units; kin selection)", ha="center", va="center", fontsize=6.4, fontweight="bold", color=bs.BLUE, zorder=3)
c1.text(5.0, 3.72, "e.g. multicellularity, eusocial insect colonies", ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)

c1.add_patch(FancyBboxPatch((0.4, 0.75), 9.2, 1.9, boxstyle="round,pad=0.10", fc="#FDF7F0", ec=bs.ORANGE_TXT, lw=0.7, zorder=2))
c1.text(5.0, 2.1, "Egalitarian transitions (unlike units; mutualism)", ha="center", va="center", fontsize=6.4, fontweight="bold", color=bs.ORANGE_TXT, zorder=3)
c1.text(5.0, 1.27, "e.g. chromosomes, eukaryotic cell + organelles", ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)

# Panel (b): Two-step scheme vs stabilising preconditions
c2.set_title("Two-step scheme & stabilising mechanisms", fontsize=8, pad=2)
s1 = FancyBboxPatch((0.5, 6.9), 9.0, 2.0, boxstyle="round,pad=0.10", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, zorder=2)
s2 = FancyBboxPatch((0.5, 3.8), 9.0, 2.25, boxstyle="round,pad=0.10", fc=GREEN_BG, ec=bs.GREEN_TXT, lw=0.8, zorder=2)
c2.add_patch(s1)
c2.add_patch(s2)
c2.text(5.0, 8.32, "Step 1: Cooperative group formation", ha="center", va="center", fontsize=6.5, fontweight="bold", color=bs.BLUE, zorder=3)
c2.text(5.0, 7.45, "units stay together or come together", ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)
c2.text(5.0, 5.45, "Step 2: Transformation into integrated entity", ha="center", va="center", fontsize=6.5, fontweight="bold", color=bs.GREEN_TXT, zorder=3)
c2.text(5.0, 4.48, "division of labour, communication,\nmutual dependence, negligible conflict", ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)
arrow(c2, (5.0, 6.76), (5.0, 6.18), color="#333333", lw=1.0, ms=8)

# Three stabilising preconditions along bottom
pre = [
    (1.85, "Unicellular\nbottleneck"),
    (5.0, "Lifetime\nmonogamy"),
    (8.15, "Repression of\ncompetition"),
]
for px, plab in pre:
    c2.add_patch(FancyBboxPatch((px - 1.35, 0.85), 2.7, 1.75, boxstyle="round,pad=0.08", fc=ORANGE_BG, ec=bs.ORANGE_TXT, lw=0.7, zorder=2))
    c2.text(px, 1.72, plab, ha="center", va="center", fontsize=6.1, fontweight="bold", color=bs.ORANGE_TXT, zorder=3)
    arrow(c2, (px, 2.72), (px, 3.65), color=bs.ORANGE_TXT, lw=0.9, ms=7)

c2.text(5.0, 0.25, "Preconditions aligning lower- and higher-level fitness", ha="center", va="center", fontsize=6.0, color="#444444")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.505, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig40_3_major_transitions_individuality"))
