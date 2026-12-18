"""Chapter 37 figures: canalisation and loss of buffering, stages of genetic assimilation, and deep mutational scanning robustness.

Usage: python -B ch37_robustness_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig37_1 (canalisation and loss of buffering),
fig37_2 (stages of genetic assimilation), fig37_4 (deep mutational scanning robustness).
Figure 37.3 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not data.
Seed 20261126 throughout.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
SEED = 20261126


# ---------------------------------------------------------------- Figure 37.1
rng = np.random.default_rng(SEED)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 72 * bs.MM), sharey=True)
fig.subplots_adjust(left=0.08, right=0.975, bottom=0.17, top=0.86, wspace=0.12)
t = np.linspace(0, 1, 200)
n_traj = 14
starts = rng.normal(0, 1.0, n_traj)
ends_buffered = rng.normal(0, 0.06, n_traj)
ends_released = rng.normal(0, 0.9, n_traj)
for s0, e0, e1 in zip(starts, ends_buffered, ends_released):
    w = 1 / (1 + np.exp(-(t - 0.45) / 0.10))
    a1.plot(t, s0 * (1 - w) + e0 * w, color=bs.BLUE, lw=0.9, alpha=0.8)
    a2.plot(t, s0 * (1 - w) + e1 * w, color=bs.ORANGE_TXT, lw=0.9, alpha=0.8)
a1.set_title("Canalised development", fontsize=8)
a2.set_title("Buffering lost (chaperone impaired or stress)", fontsize=8)
for a in (a1, a2):
    a.set_xlabel("Developmental time")
    a.set_xlim(0, 1)
    a.set_xticks([0, 1])
    a.set_xticklabels(["start", "adult"])
    a.set_yticks([])
a1.set_ylabel("Phenotype")
a1.set_ylim(-2.6, 2.6)
a1.text(0.98, -2.4, "invariant adult phenotype", ha="right", va="bottom", fontsize=6.5, color=bs.BLUE)
a2.text(0.98, -2.4, "cryptic variation released", ha="right", va="bottom", fontsize=6.5, color=bs.ORANGE_TXT)
fig.text(0.012, 0.91, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.515, 0.91, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig37_1_canalisation_loss_of_buffering"))
print("fig37_1 sd adult phenotype buffered", round(float(ends_buffered.std()), 3), "released", round(float(ends_released.std()), 3))


# ---------------------------------------------------------------- Figure 37.2
fig = plt.figure(figsize=(160 * bs.MM, 70 * bs.MM))
axes = [fig.add_axes([0.02 + i * 0.33, 0.06, 0.31, 0.80]) for i in range(3)]
titles = ["Ancestral population", "Selection on standing variation", "Assimilated phenotype"]
notes = ["environmental stimulus\ninduces a phenocopy", "alleles that favour the trait\nincrease over generations",
         "trait expressed without\nthe original stimulus"]
rng = np.random.default_rng(SEED + 2)
for i, a in enumerate(axes):
    a.set_xlim(0, 10)
    a.set_ylim(0, 10)
    a.axis("off")
    a.set_xticks([])
    a.set_yticks([])
    a.set_title(titles[i], fontsize=8, pad=2)
    # threshold diagram: liability vs threshold
    a.plot([0.8, 9.2], [3.0, 3.0], color="#333333", lw=0.8)
    thr_env, thr_none = 4.6, 6.6
    a.plot([0.8, 9.2], [thr_env, thr_env], color=bs.ORANGE_TXT, lw=0.9, ls="--")
    a.plot([0.8, 9.2], [thr_none, thr_none], color=bs.GREY_TXT, lw=0.9, ls=":")
    shift = [0.3, 1.3, 2.6][i]
    vals = rng.normal(3.4 + shift, 0.85, 70)
    # keep every individual above the baseline (y = 3.0): values drawn below 3.3 are
    # folded back above 3.3 instead of being cut off, so no dots pile up on one line
    vals = np.where(vals < 3.3, 3.3 + 0.25 * (3.3 - vals), vals)
    xs = rng.uniform(1.2, 8.8, 70)
    above_env = vals >= thr_env
    # panels a and b: the stimulus is present, so the threshold is lowered;
    # panel c: no stimulus, the trait appears only above the higher threshold
    show_trait = above_env if i < 2 else vals >= thr_none
    a.plot(xs[~show_trait], vals[~show_trait], "o", ms=2.6, color="#9A9A9A", mec="none")
    a.plot(xs[show_trait], vals[show_trait], "o", ms=3.0, color=bs.GREEN, mec="none")
    a.set_ylim(0.5, 10)
    a.text(5.0, 1.6, notes[i], ha="center", va="center", fontsize=6.5)
    if i == 0:
        a.text(0.8, 8.3, "dashed: threshold with stimulus\ndotted: threshold without stimulus", ha="left", va="top",
               fontsize=6.0, color="#333333", linespacing=1.4)
    if i < 2:
        fig.patches.append(FancyArrowPatch((0.325 + i * 0.33, 0.52), (0.345 + i * 0.33, 0.52),
                                           transform=fig.transFigure, arrowstyle="-|>", mutation_scale=9,
                                           color=bs.GREY_TXT, lw=0.9))
for x, s in zip((0.012, 0.342, 0.672), "abc"):
    fig.text(x, 0.90, s, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig37_2_genetic_assimilation_stages"))


# ---------------------------------------------------------------- Figure 37.3 -> fig37_4
rng = np.random.default_rng(SEED + 4)
fig, (c1, c2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 72 * bs.MM))
fig.subplots_adjust(left=0.08, right=0.975, bottom=0.22, top=0.87, wspace=0.30)
# panel a: fluorescence effects of avGFP derivatives, illustrative, matching the caption proportions
single = np.concatenate([rng.normal(0.45, 0.16, 750), rng.normal(1.0, 0.06, 250)])
four = np.concatenate([rng.normal(0.02, 0.015, 500), rng.normal(0.35, 0.18, 500)])
bins = np.linspace(0, 1.25, 40)
c1.hist(single, bins=bins, density=True, histtype="stepfilled", color=bs.BLUE, alpha=0.55, label="single mutations")
c1.hist(four, bins=bins, density=True, histtype="step", color=bs.ORANGE_TXT, lw=1.6, label="four mutations")
c1.set_xlabel("Fluorescence relative to wild-type avGFP")
c1.set_ylabel("Density")
c1.set_ylim(0, 15)
c1.set_title("Local landscape of avGFP", fontsize=8)
c1.legend(frameon=False, fontsize=6.5, loc="upper right")
c1.text(0.97, 0.76, "3/4 of single mutants\nshow reduced fluorescence", transform=c1.transAxes, fontsize=6.5, ha="right", va="top")
c1.text(0.13, 0.62, "half of four-mutation\nderivatives are\nnon-fluorescent", transform=c1.transAxes, fontsize=6.5, ha="left", va="top")

# panel b: substitution tolerance, Met highest, Pro lowest
subs = ["Met", "Ala", "Ser", "Gly", "Leu", "Lys", "Glu", "Pro"]
tol = [0.86, 0.74, 0.71, 0.66, 0.62, 0.57, 0.52, 0.31]
cols = [bs.GREEN if s == "Met" else (bs.RED if s == "Pro" else bs.BLUE) for s in subs]
c2.bar(np.arange(len(subs)), tol, color=cols, width=0.7)
c2.set_xticks(np.arange(len(subs)))
c2.set_xticklabels(subs)
c2.set_xlabel("Substituted amino acid")
c2.set_ylabel("Fraction of tolerated substitutions")
c2.set_ylim(0, 1.0)
c2.set_title("Tolerance across 14 proteins", fontsize=8)
c2.text(0.6, 0.93, "most tolerated", ha="left", va="center", fontsize=6.5, color=bs.GREEN_TXT)
c2.text(7, 0.34, "least\ntolerated", ha="center", va="bottom", fontsize=6.5, color=bs.RED)
fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.515, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig37_4_deep_mutational_scanning_robustness"))
print("fig37_4 single mutants reduced", round(float(np.mean(single < 0.9)), 3),
      "four-mutation non-fluorescent", round(float(np.mean(four < 0.1)), 3))
