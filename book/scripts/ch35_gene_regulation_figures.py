"""Chapter 35 figures: lac operon control, chromatin accessibility and footprints, and sequence-to-expression models.

Usage: python -B ch35_gene_regulation_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig35_1 (lac operon control),
fig35_3 (chromatin accessibility and transcription-factor footprints), fig35_4 (sequence-to-expression
deep models). Figure 35.2 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not data.
Seed 20261126 throughout.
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
SEED = 20261126


def arrow(ax, p, q, pa=None, pb=None, color=None, rad=0.0, style="-|>", lw=0.9, z=5, ms=8):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color or bs.GREY_TXT,
                                 lw=lw, connectionstyle="arc3,rad=%s" % rad, patchA=pa, patchB=pb,
                                 shrinkA=1 if pa is not None else 0, shrinkB=1 if pb is not None else 0,
                                 zorder=z))


def panel_label(fig, x, y, s):
    fig.text(x, y, s, fontsize=10, fontweight="bold", va="bottom")


# ---------------------------------------------------------------- Figure 35.1
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
a1 = fig.add_axes([0.02, 0.05, 0.52, 0.85])
a2 = fig.add_axes([0.625, 0.17, 0.345, 0.70])
a1.set_xlim(0, 10)
a1.set_ylim(0, 10)
a1.axis("off")
a1.set_xticks([])
a1.set_yticks([])
a1.set_title("lac operon: repressor looping and CRP", fontsize=8, pad=2)

# DNA drawn as a loop between O3 and O1, straight elsewhere
t = np.linspace(np.pi, 0, 100)
lx, ly = 3.3 + 2.35 * np.cos(t), 3.2 + 2.6 * np.sin(t)
a1.plot([0.3, 0.95], [3.2, 3.2], color="#333333", lw=1.2, zorder=1)
a1.plot(lx, ly, color="#333333", lw=1.2, zorder=1)
a1.plot([5.65, 9.7], [3.2, 3.2], color="#333333", lw=1.2, zorder=1)

def marker(x, y, w, h, lab, fc, tc):
    a1.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=fc, ec="#333333", lw=0.6, zorder=2))
    a1.text(x, y, lab, ha="center", va="center", fontsize=6.5, color=tc, zorder=3)

marker(0.95, 3.2, 0.8, 0.62, "O3", bs.ORANGE, "#000000")
marker(4.05, 5.55, 1.1, 0.62, "CRP", bs.GREEN, "#000000")
marker(4.95, 4.25, 1.15, 0.62, "promoter", "#D9D9D9", "#000000")
marker(5.65, 3.2, 0.8, 0.62, "O1", bs.ORANGE, "#000000")
a1.add_patch(Rectangle((6.6, 2.89), 1.5, 0.62, fc=bs.BLUE_BG, ec="#333333", lw=0.6, zorder=2))
a1.text(7.35, 3.2, "lacZ", ha="center", va="center", fontsize=6.5, zorder=3)
marker(8.75, 3.2, 0.8, 0.62, "O2", bs.ORANGE, "#000000")
a1.text(9.25, 2.55, "lacYA", ha="left", va="center", fontsize=6.5)

# tetrameric Lac repressor bridging O3 and O1 across the DNA loop
for cx, cy in [(2.85, 6.3), (3.75, 6.3), (2.85, 7.1), (3.75, 7.1)]:
    a1.add_patch(Circle((cx, cy), 0.40, fc=bs.RED_BG, ec=bs.RED, lw=0.7, zorder=3))
a1.text(4.45, 6.7, "LacI", ha="left", va="center", fontsize=6.5, zorder=4)
a1.text(3.3, 8.05, "tetrameric Lac repressor", ha="center", va="center", fontsize=6.5)
a1.plot([1.15, 2.5], [3.55, 6.35], color=bs.RED, lw=0.8, ls=(0, (2, 1.5)), zorder=2)
a1.plot([5.45, 4.1], [3.55, 6.35], color=bs.RED, lw=0.8, ls=(0, (2, 1.5)), zorder=2)
a1.text(3.3, 4.3, "DNA loop", ha="center", va="center", fontsize=6.5, color="#333333")
a1.text(0.35, 6.7, "bridges\nO3 and O1", ha="left", va="center", fontsize=6.5, color=bs.RED)

# transcription arrow after the operon start
arrow(a1, (6.4, 3.95), (8.2, 3.95), color=bs.BLUE)
a1.text(7.3, 4.3, "transcription", ha="center", va="bottom", fontsize=6.5, color=bs.BLUE)
a1.add_patch(Rectangle((1.2, 1.45), 0.45, 0.35, fc=bs.GREEN, ec="#333333", lw=0.5, zorder=2))
a1.text(1.8, 1.62, "CRP site (green): CRP-cAMP recruits RNA polymerase", ha="left", va="center", fontsize=6.5)

# panel b: input function, illustrative
iptg = np.linspace(0, 1, 200)
def hill(x, k, n):
    return x ** n / (k ** n + x ** n)
for lab, top, col, ls in [("with cAMP (no glucose)", 1.0, bs.BLUE, "-"),
                         ("low cAMP (glucose)", 0.22, bs.ORANGE_TXT, "--")]:
    y = 0.01 + (top - 0.01) * (0.015 + 0.985 * hill(iptg, 0.45, 3))
    a2.plot(iptg, y, color=col, lw=1.6, ls=ls, label=lab)
a2.set_xlabel("IPTG (inducer)")
a2.set_ylabel("lacZYA expression (relative)")
a2.set_xlim(0, 1)
a2.set_ylim(0, 1.1)
a2.set_xticks([0, 0.5, 1.0])
a2.set_xticklabels(["none", "medium", "high"])
a2.set_title("Cis-regulatory input function", fontsize=8)
a2.legend(frameon=False, fontsize=6.5, loc="upper left")
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.545, 0.90, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig35_1_lac_operon_control"))


# ---------------------------------------------------------------- Figure 35.3
rng = np.random.default_rng(SEED)
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
b1 = fig.add_axes([0.11, 0.16, 0.41, 0.72])
b2 = fig.add_axes([0.62, 0.16, 0.35, 0.72])
x = np.linspace(0, 6, 600)
def peak(c, w, h):
    return h * np.exp(-0.5 * ((x - c) / w) ** 2)
types = [("Neuron", [peak(1.2, 0.18, 0.9), peak(3.0, 0.2, 0.3)]),
         ("Hepatocyte", [peak(1.2, 0.18, 0.35), peak(4.4, 0.22, 0.95)]),
         ("T cell", [peak(1.2, 0.18, 0.6), peak(3.0, 0.2, 0.8)]),
         ("Epithelium", [peak(4.4, 0.22, 0.4), peak(5.4, 0.15, 0.7)])]
for i, (name, peaks) in enumerate(types):
    base = (len(types) - 1 - i) * 1.25
    y = sum(peaks) + 0.03
    b1.fill_between(x, base, base + y, color=bs.BLUE, alpha=0.75, lw=0)
    b1.plot(x, base + y, color=bs.BLUE, lw=0.6)
    b1.text(-0.12, base + 0.30, name, ha="right", va="center", fontsize=6.5, clip_on=False)
b1.set_xlim(0, 6)
b1.set_ylim(-0.1, 5.3)
b1.set_xticks([])
b1.set_yticks([])
b1.set_xlabel("Position along a regulatory locus")
b1.set_ylabel("")
b1.set_title("Accessibility differs between cell types", fontsize=8)
for s in ("top", "right", "left"):
    b1.spines[s].set_visible(False)

# footprint: cleavage profile with a protected dip at the TF binding site
pos = np.linspace(-60, 60, 241)
prof = np.ones_like(pos) * 1.0
prof += 1.6 * np.exp(-0.5 * ((pos + 9) / 2.2) ** 2) + 1.3 * np.exp(-0.5 * ((pos - 10) / 2.2) ** 2)
prof -= 0.85 * np.exp(-0.5 * (pos / 5.0) ** 2)
prof += rng.normal(0, 0.05, size=pos.size)
b2.plot(pos, prof, color="#333333", lw=0.9)
b2.axvspan(-7, 7, color=bs.BLUE_BG, zorder=0)
b2.add_patch(Rectangle((-7, 2.75), 14, 0.28, fc=bs.ORANGE, ec="none", zorder=3))
b2.text(0, 3.15, "TF binding site", ha="center", va="bottom", fontsize=6.5)
b2.annotate("footprint:\nprotected bases", xy=(0, 0.2), xytext=(-52, 2.2), fontsize=6.5, ha="left",
            va="center", arrowprops=dict(arrowstyle="-|>", color=bs.GREY_TXT, lw=0.7))
b2.set_xlim(-60, 60)
b2.set_ylim(0, 3.6)
b2.set_xlabel("Distance from motif centre (bp)")
b2.set_ylabel("DNase I cleavage")
b2.set_title("Nucleotide-resolution footprint", fontsize=8)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.55, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig35_3_chromatin_accessibility_footprints"))


# ---------------------------------------------------------------- Figure 35.4
rng = np.random.default_rng(SEED + 4)
fig, (c1, c2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 74 * bs.MM))
fig.subplots_adjust(left=0.075, right=0.975, bottom=0.17, top=0.87, wspace=0.30)
# panel a: across genes on the reference genome
g_obs = rng.normal(0, 1.6, 400)
g_pred = 0.80 * g_obs + rng.normal(0, 0.9, 400)
r_gene = np.corrcoef(g_obs, g_pred)[0, 1]
c1.plot(g_obs, g_pred, "o", ms=2.6, color=bs.BLUE, mec="none", alpha=0.7)
lim = [-5.5, 5.5]
c1.plot(lim, lim, color=bs.GREY_TXT, lw=0.7, ls="--")
c1.set_xlim(lim)
c1.set_ylim(lim)
c1.set_xlabel("Observed expression across genes")
c1.set_ylabel("Predicted expression")
c1.set_title("Across genes, reference genome", fontsize=8)
c1.text(0.04, 0.95, "r = %.2f" % r_gene, transform=c1.transAxes, ha="left", va="top", fontsize=7)

# panel b: cis-regulatory variant effects across individuals (illustrative)
n_var = 220
obs_eff = rng.normal(0, 1.0, n_var)
pred_eff = 0.30 * obs_eff + rng.normal(0, 0.95, n_var)
same = np.sign(pred_eff) == np.sign(obs_eff)
r_ind = np.corrcoef(obs_eff, pred_eff)[0, 1]
wrong = 1 - same.mean()
c2.axhline(0, color=bs.GREY_TXT, lw=0.6)
c2.axvline(0, color=bs.GREY_TXT, lw=0.6)
c2.plot(obs_eff[same], pred_eff[same], "o", ms=3.0, color=bs.BLUE, mec="none", alpha=0.75, label="same direction")
c2.plot(obs_eff[~same], pred_eff[~same], "o", ms=3.0, color=bs.RED, mec="none", alpha=0.8, label="opposite direction")
c2.set_xlim(-3.6, 3.6)
c2.set_ylim(-3.3, 3.3)
c2.set_xticks([-3, -2, -1, 0, 1, 2, 3])
c2.set_yticks([-3, -2, -1, 0, 1, 2, 3])
c2.set_xlabel("Observed effect of cis-regulatory variant")
c2.set_ylabel("Predicted effect")
c2.set_title("Across individuals, personal genomes", fontsize=8)
c2.text(0.03, 0.96, "r = %.2f\n%.0f%% opposite direction" % (r_ind, 100 * wrong), transform=c2.transAxes,
        ha="left", va="top", fontsize=7)
c2.legend(frameon=False, fontsize=6.5, loc="lower right", handletextpad=0.2)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.515, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig35_4_sequence_to_expression_models"))
print("fig35_4 across-gene r", round(float(r_gene), 3))
print("fig35_4 across-individual r", round(float(r_ind), 3), "opposite direction", round(float(wrong), 3))
