"""Chapter 36 figures: stickleback Pitx1 enhancer deletions, transcriptome hourglass profiles, and promoter conservation versus enhancer turnover.

Usage: python -B ch36_regulation_form_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig36_1 (stickleback Pitx1 enhancer),
fig36_2 (hourglass profiles), fig36_4 (promoter conservation versus enhancer turnover).
Figure 36.3 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not data.
Seed 20261126 throughout.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
SEED = 20261126


def arrow(ax, p, q, color=None, lw=0.9, ms=8):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color or bs.GREY_TXT,
                                 lw=lw, zorder=5))


# ---------------------------------------------------------------- Figure 36.1
fig = plt.figure(figsize=(160 * bs.MM, 72 * bs.MM))
a1 = fig.add_axes([0.02, 0.04, 0.48, 0.86])
a2 = fig.add_axes([0.51, 0.04, 0.48, 0.86])
for a in (a1, a2):
    a.set_xlim(0, 10)
    a.set_ylim(0, 10)
    a.axis("off")
    a.set_xticks([])
    a.set_yticks([])


def locus(a, deletions, title, expression, pelvis, bold_col):
    a.set_title(title, fontsize=8, pad=2)
    a.plot([0.5, 9.5], [6.6, 6.6], color="#333333", lw=1.2, zorder=1)
    a.add_patch(Rectangle((1.0, 6.25), 3.0, 0.7, fc=bs.ORANGE, ec="#333333", lw=0.6, zorder=2))
    a.text(2.5, 6.6, "pelvic enhancer", ha="center", va="center", fontsize=6.5, zorder=3)
    a.add_patch(Rectangle((1.0, 5.78), 3.0, 0.28, fc="#FBE3CC", ec="#A34F00", lw=0.5, hatch="////", zorder=2))
    a.text(2.5, 5.35, "TG-rich fragile region", ha="center", va="center", fontsize=6.5, color=bs.ORANGE_TXT)
    for gx in (6.2, 7.1, 8.0):
        a.add_patch(Rectangle((gx, 6.2), 0.6, 0.8, fc=bs.BLUE, ec="#333333", lw=0.5, zorder=2))
    a.plot([5.9, 8.9], [6.6, 6.6], color=bs.BLUE, lw=1.0, zorder=1)
    a.text(7.4, 7.3, "$\\mathit{Pitx1}$ gene", ha="center", va="bottom", fontsize=7)
    a.text(7.4, 5.75, "coding sequence\nunchanged", ha="center", va="top", fontsize=6.5)
    for (x0, x1) in deletions:
        yb = 7.45
        a.plot([x0, x1], [yb, yb], color=bs.RED, lw=0.8, zorder=3)
        a.plot([x0, x0], [yb - 0.15, yb + 0.15], color=bs.RED, lw=0.8)
        a.plot([x1, x1], [yb - 0.15, yb + 0.15], color=bs.RED, lw=0.8)
        xm = (x0 + x1) / 2
        a.plot([xm - 0.16, xm + 0.16], [yb - 0.18, yb + 0.18], color=bs.RED, lw=1.0)
        a.plot([xm - 0.16, xm + 0.16], [yb + 0.18, yb - 0.18], color=bs.RED, lw=1.0)
    if deletions:
        a.text(2.5, 7.9, "recurrent deletions", ha="center", va="bottom", fontsize=6.5, color=bs.RED)
    else:
        a.text(2.5, 7.9, "enhancer intact", ha="center", va="bottom", fontsize=6.5, color=bs.GREEN_TXT)
    arrow(a, (4.2, 6.6), (5.7, 6.6))
    a.text(5.0, 3.9, expression, ha="center", va="center", fontsize=6.5)
    a.text(5.0, 2.6, pelvis, ha="center", va="center", fontsize=7.5, fontweight="bold", color=bold_col)


locus(a1, [], "Marine threespine stickleback", "$\\mathit{Pitx1}$ expressed in pelvic precursors", "full pelvis", bs.GREEN_TXT)
locus(a2, [(1.2, 2.4), (2.1, 3.8), (1.5, 3.3)], "Freshwater populations",
      "$\\mathit{Pitx1}$ expression in the pelvis\nreduced or lost", "reduced or absent pelvis", bs.RED)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.50, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig36_1_stickleback_pitx1_enhancer"))


# ---------------------------------------------------------------- Figure 36.2
rng = np.random.default_rng(SEED)
fig, (b1, b2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 74 * bs.MM))
fig.subplots_adjust(left=0.095, right=0.975, bottom=0.34, top=0.87, wspace=0.30)
stage = np.linspace(0, 1, 300)


def hourglass(x, early, mid, late, centre=0.45, width=0.17):
    left = mid + (early - mid) * (1 - np.exp(-0.5 * ((x - centre) / width) ** 2))
    right = mid + (late - mid) * (1 - np.exp(-0.5 * ((x - centre) / width) ** 2))
    return np.where(x < centre, left, right)


cols = [bs.BLUE, "#4C9BD1", bs.GREEN_TXT, bs.ORANGE_TXT, bs.RED, bs.PURPLE]
for k in range(6):
    y = hourglass(stage, 0.62 + 0.22 * rng.random(), 0.10 + 0.05 * rng.random(), 0.62 + 0.22 * rng.random())
    b1.plot(stage, y, color=cols[k], lw=1.2)
b1.axvspan(0.33, 0.57, color=bs.GREY_LIGHT, zorder=0)
b1.text(0.45, 0.97, "phylotypic\nperiod", ha="center", va="top", fontsize=6.5, color="#333333")
b1.set_xlim(0, 1)
b1.set_ylim(0, 1.0)
b1.set_xticks([0.08, 0.45, 0.9])
b1.set_xticklabels(["early", "phylotypic\nstage", "late"])
b1.set_xlabel("Developmental stage")
b1.set_ylabel("Expression divergence\nbetween species")
b1.set_title("Six $\\mathit{Drosophila}$ species", fontsize=8)

for name, col, centre, early, late, sig in [
        ("$\\mathit{Danio\\ rerio}$", bs.BLUE, 0.42, 0.75, 0.85, True),
        ("$\\mathit{D.\\ melanogaster}$", bs.ORANGE_TXT, 0.50, 0.80, 0.70, True),
        ("$\\mathit{Arabidopsis\\ thaliana}$", bs.GREEN_TXT, 0.55, 0.70, 0.80, False)]:
    y = hourglass(stage, early, 0.30, late, centre=centre, width=0.18)
    lab = name + (" (hourglass supported)" if sig else " (not significant)")
    b2.plot(stage, y, color=col, lw=1.4, ls="-" if sig else "--", label=lab)
b2.set_xlim(0, 1)
b2.set_ylim(0, 1.0)
b2.set_xticks([0.08, 0.5, 0.9])
b2.set_xticklabels(["early", "middle", "late"])
b2.set_xlabel("Embryogenesis")
b2.set_ylabel("Transcriptome divergence index")
b2.set_title("Hourglass profiles in three species", fontsize=8)
b2.legend(frameon=False, fontsize=6.5, loc="upper center", bbox_to_anchor=(0.5, -0.27), ncol=1, handlelength=2.2)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.515, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig36_2_hourglass_profiles"))


# ---------------------------------------------------------------- Figure 36.4
rng = np.random.default_rng(SEED + 6)
fig, (c1, c2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 74 * bs.MM))
fig.subplots_adjust(left=0.10, right=0.975, bottom=0.18, top=0.87, wspace=0.36)
species = np.arange(1, 21)
prom = np.clip(np.round(rng.normal(15.5, 3.2, 260)), 1, 20)
enh = np.clip(np.round(rng.gamma(2.0, 2.2, 260)), 1, 20)
bins = np.arange(0.5, 21.5, 1)
c1.hist(prom, bins=bins, density=True, histtype="stepfilled", color=bs.BLUE, alpha=0.55, label="promoters")
c1.hist(enh, bins=bins, density=True, histtype="step", color=bs.ORANGE_TXT, lw=1.6, label="enhancers")
c1.set_xlabel("Species with conserved activity (of 20)")
c1.set_ylabel("Proportion of elements")
c1.set_xlim(0.5, 20.5)
c1.set_title("Liver promoters and enhancers", fontsize=8)
c1.legend(frameon=False, fontsize=6.5, loc="upper center")

groups = ["complex, conserved\nregulatory landscapes", "mainly recently\nevolved enhancers"]
stab = [0.82, 0.55]
err = [0.05, 0.08]
c2.bar([0, 1], stab, yerr=err, width=0.55, color=[bs.BLUE, bs.ORANGE], ecolor="#333333", capsize=3)
c2.set_xticks([0, 1])
c2.set_xticklabels(groups)
c2.set_ylabel("Expression stability across 15 livers")
c2.set_ylim(0, 1.0)
c2.set_title("Gene expression stability", fontsize=8)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.515, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig36_4_promoter_conservation_enhancer_turnover"))
print("fig36_4 median species conserved: promoters", float(np.median(prom)), "enhancers", float(np.median(enh)))
