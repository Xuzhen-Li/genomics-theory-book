"""Chapter 33 figures: time-shift assay, bacterium-phage coevolution modes, and the pan-NLRome.

Usage: python -B ch33_coevolution_figures.py OUTDIR
The output file names follow the figure numbers in the chapter, which are ordered by appearance:
fig33_1 (time-shift assay), fig33_2 (bacterium-phage coevolution modes), fig33_4 (pan-NLRome).
Figure 33.1 is a published figure and is not drawn by this script.
Seed 20261126 throughout. All three figures are schematics with illustrative values, not empirical datasets.
Figure 33.1. Panel a: design of a time-shift experiment; hosts sampled in the past, the present and the future
are each tested against parasites from the past, the present and the future. Panel b: expected infectivity of
parasites on hosts for each combination of sampling times, under a directional arms race (infectivity depends on
the difference between parasite and host sampling time) and under fluctuating selection (infectivity is highest
when host and parasite are contemporary).
Figure 33.2. Panel a: bacterial resistance range and phage infectivity range over transfers under directional
arms-race dynamics. Panel b: host resistance to phages from earlier, contemporary and later transfers under
fluctuating selection, highest against contemporary phages.
Figure 33.4. Panel a: fraction of the pan-NLRome of Arabidopsis thaliana discovered as more accessions are
sampled. Panel b: allelic diversity of NLR groups, with a highly variable subset and conserved groups.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()

TIMES = ["past", "present", "future"]


def arrow(ax, p0, p1, color, lw=0.9):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=7, color=color, lw=lw,
                                 shrinkA=1, shrinkB=1, zorder=2))


# ---------------------------------------------------------------- Figure 33.1
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
a1 = fig.add_axes([0.02, 0.05, 0.40, 0.86])
a1.set_xlim(0, 10)
a1.set_ylim(0, 10)
a1.axis("off")
a1.set_xticks([])
a1.set_yticks([])
a1.set_title("Time-shift design", fontsize=8)
a1.text(1.7, 9.0, "hosts", ha="center", va="center", fontsize=7.5, fontweight="bold")
a1.text(7.6, 9.0, "parasites", ha="center", va="center", fontsize=7.5, fontweight="bold")
ys = [7.2, 4.9, 2.6]
for y, t in zip(ys, TIMES):
    a1.add_patch(FancyBboxPatch((0.3, y - 0.7), 2.8, 1.4, boxstyle="round,pad=0,rounding_size=0.15",
                                fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.7))
    a1.text(1.7, y, t, ha="center", va="center", fontsize=7)
    a1.add_patch(FancyBboxPatch((6.2, y - 0.7), 2.8, 1.4, boxstyle="round,pad=0,rounding_size=0.15",
                                fc="#FDEBD8", ec=bs.ORANGE_TXT, lw=0.7))
    a1.text(7.6, y, t, ha="center", va="center", fontsize=7)
for yh in ys:
    for yp in ys:
        arrow(a1, (6.15, yp), (3.15, yh), "#9A9A9A", lw=0.6)
a1.text(5.0, 0.75, "arrows: infectivity assays, each host time × each parasite time", ha="center", va="center", fontsize=6.5)

# panel b: two heat maps
from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list("inf", ["#F4F4F4", "#9CC3DF", bs.BLUE])
i = np.arange(3)
H, P = np.meshgrid(i, i, indexing="ij")  # rows host time, cols parasite time
arms = 0.5 + 0.18 * (P - H)
fluc = 0.85 - 0.25 * np.abs(P - H)
axes_b = [fig.add_axes([0.50, 0.20, 0.21, 0.58]), fig.add_axes([0.765, 0.20, 0.21, 0.58])]
for ax, M, title in zip(axes_b, [arms, fluc], ["Arms race", "Fluctuating selection"]):
    ax.imshow(M, cmap=cmap, vmin=0.1, vmax=0.95, origin="upper")
    for r in range(3):
        for c in range(3):
            v = M[r, c]
            ax.text(c, r, "%.2f" % v, ha="center", va="center", fontsize=6.5,
                    color="#000000")
    ax.set_xticks(range(3))
    ax.set_yticks(range(3))
    ax.set_xticklabels(TIMES, fontsize=6.5)
    ax.set_xlabel("Parasite time", fontsize=7)
    ax.set_title(title, fontsize=8)
    ax.tick_params(length=0)
axes_b[0].set_yticklabels(TIMES, fontsize=6.5)
axes_b[0].set_ylabel("Host time", fontsize=7)
axes_b[1].set_yticklabels([])
fig.text(0.75, 0.93, "Expected infectivity (illustrative)", ha="center", va="center", fontsize=8)
a1.text(-0.02, 1.02, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
axes_b[0].text(-0.42, 1.12, "b", transform=axes_b[0].transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig33_1_time_shift_assay"))

# ---------------------------------------------------------------- Figure 33.2
fig, (b1, b2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 72 * bs.MM))
fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.86, wspace=0.30)
t = np.arange(0, 21, 2)
res = np.clip(0.15 + 0.035 * t, 0, 1)
inf = np.clip(0.10 + 0.030 * t + 0.03 * np.sin(t / 2.5), 0, 1)
b1.plot(t, res, "-o", color=bs.BLUE, ms=3.2, lw=1.4, label="bacterial resistance range")
b1.plot(t, inf, "-s", color=bs.ORANGE, ms=3.2, lw=1.4, label="phage infectivity range")
b1.set_xlabel("Transfer")
b1.set_ylabel("Range (fraction of types)")
b1.set_ylim(0, 1.0)
b1.set_xlim(0, 20.5)
b1.set_xticks([0, 5, 10, 15, 20])
b1.set_title("Arms race: escalation", fontsize=8)
b1.legend(frameon=False, fontsize=6.5, loc="upper left")

shifts = ["past\nphages", "contemporary\nphages", "future\nphages"]
vals = [0.42, 0.74, 0.47]
xb = np.arange(3)
b2.bar(xb, vals, width=0.6, color=[bs.GREY_BAND, bs.GREEN, bs.GREY_BAND])
b2.set_xticks(xb)
b2.set_xticklabels(shifts)
b2.set_ylabel("Hosts resistant (fraction)")
b2.set_ylim(0, 1.0)
b2.set_title("Fluctuating selection", fontsize=8)
for xi, v in enumerate(vals):
    b2.text(xi, v + 0.03, "%.2f" % v, ha="center", va="bottom", fontsize=6.5)
for a, l in ((b1, "a"), (b2, "b")):
    a.text(-0.13, 1.04, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig33_2_bacterium_phage_coevolution_modes"))

# ---------------------------------------------------------------- Figure 33.4
fig, (c1, c2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 72 * bs.MM))
fig.subplots_adjust(left=0.075, right=0.985, bottom=0.19, top=0.86, wspace=0.30)
n = np.arange(1, 65)
frac = 1 - np.exp(-n / 13.0)
frac = frac / frac[-1] * 0.995
c1.plot(n, frac * 100, color=bs.BLUE, lw=1.6)
c1.axhline(95, color=bs.GREY_TXT, lw=0.7, ls="--")
n95 = n[np.argmax(frac >= 0.95)]
c1.axvline(n95, color=bs.GREY_TXT, lw=0.7, ls="--")
c1.text(n95 + 1.5, 40, "95%% with\n%d accessions" % n95, fontsize=6.5, color="#333333")
c1.text(1.5, 96.5, "95%", fontsize=6.5, color=bs.GREY_TXT, ha="left", va="bottom")
c1.set_xlabel("Sampled accessions")
c1.set_ylabel("Pan-NLRome discovered (%)")
c1.set_xlim(0, 65)
c1.set_ylim(0, 105)
c1.set_title("Saturation of the pan-NLRome", fontsize=8)

groups = ["TNL\nhv", "CNL\nhv", "TNL\nconserved", "CNL\nconserved", "RNL"]
div = [0.082, 0.071, 0.018, 0.015, 0.011]
cols = [bs.ORANGE, bs.ORANGE, bs.BLUE, bs.BLUE, bs.BLUE]
xg = np.arange(len(groups))
c2.bar(xg, div, width=0.62, color=cols)
c2.set_xticks(xg)
c2.set_xticklabels(groups, fontsize=6.5)
c2.set_ylabel("Allelic diversity (illustrative)")
c2.set_ylim(0, 0.10)
c2.set_title("Diversity by NLR group", fontsize=8)
h = [Rectangle((0, 0), 1, 1, color=bs.ORANGE), Rectangle((0, 0), 1, 1, color=bs.BLUE)]
c2.legend(h, ["highly variable (hv)", "conserved"], frameon=False, fontsize=6.5, loc="upper right")
for a, l in ((c1, "a"), (c2, "b")):
    a.text(-0.13, 1.04, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig33_4_pan_nlrome_diversity"))
