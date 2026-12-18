"""Chapter 43 figures: reciprocal transplants and local adaptation, genotype-environment association and genomic offset, and evolutionary rescue trajectories.

Usage: python -B ch43_local_adaptation_rescue_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig43_1 (reciprocal transplants),
fig43_2 (GEA & genomic offset), fig43_3 (evolutionary rescue trajectories).
Figure 43.4 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not empirical data.
Seed 20261126 throughout.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
SEED = 20261126

# ---------------------------------------------------------------- Figure 43.1
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
a1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
a2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): Two-site reciprocal transplant (deme x habitat interaction)
sites = [0, 1]
pop_a = [1.00, 0.58]  # Pop A native to Site A
pop_b = [0.62, 1.00]  # Pop B native to Site B
a1.plot(sites, pop_a, "-o", color=bs.BLUE, lw=1.7, ms=5.5, label="Population A (native A)")
a1.plot(sites, pop_b, "--s", color=bs.ORANGE_TXT, lw=1.7, ms=5.5, label="Population B (native B)")
a1.text(0.05, 1.03, "home", ha="left", va="bottom", fontsize=6.0, color=bs.BLUE)
a1.text(0.95, 1.03, "home", ha="right", va="bottom", fontsize=6.0, color=bs.ORANGE_TXT)
a1.set_xticks([0, 1])
a1.set_xticklabels(["Habitat A", "Habitat B"], fontsize=7.0)
a1.set_xlim(-0.25, 1.25)
a1.set_ylim(0.45, 1.38)
a1.set_ylabel("Relative fitness")
a1.set_title("Reciprocal transplant (deme × habitat)", fontsize=8)
a1.legend(frameon=False, fontsize=6.0, loc="upper center")

# Panel (b): Reported local advantage frequencies (0.71 cross-taxon, 71.0% plant sites, 45.3% of 1032 pairs) + snow-removal disruption
cats = ["Cross-taxon\nsurvey", "Plant sites\n(meta-anal.)", "Plant pairs\n(n = 1,032)", r"$\mathit{B.\ stricta}$" + "\nsnow-rem."]
vals = [71.0, 71.0, 45.3, 18.0]
cols = [bs.BLUE, bs.BLUE, bs.GREEN_TXT, bs.RED]
x = np.arange(len(cats))
a2.bar(x, vals, width=0.55, color=cols, alpha=0.88)
for xi, v, lbl in zip(x, vals, ["71%", "71.0%", "45.3%", "disrupted"]):
    a2.text(xi, v + 2.5, lbl, ha="center", va="bottom", fontsize=6.0,
            color="#B0201C" if lbl == "disrupted" else "#222222", fontweight="bold" if lbl == "disrupted" else "normal")
a2.set_xticks(x)
a2.set_xticklabels(cats, fontsize=6.0)
a2.set_ylim(0, 96)
a2.set_ylabel("Local advantage frequency (%)")
a2.set_title("Local advantage & climate disruption", fontsize=8)

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig43_1_reciprocal_transplant_local_adaptation"))

# ---------------------------------------------------------------- Figure 43.2
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
b1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
b2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): Gradient-forest multilocus turnover along temperature gradient (nonlinear threshold e.g. GIGANTEA-5)
temp = np.linspace(-4, 12, 200)
gi5 = 0.08 + 0.78 / (1.0 + np.exp(-0.95 * (temp - 4.2)))
ref_bg = 0.04 + 0.28 * ((temp + 4.0) / 16.0)
b1.plot(temp, gi5, color=bs.BLUE, lw=1.8, label=r"candidate ($\mathit{GIGANTEA\text{-}5}$)")
b1.plot(temp, ref_bg, color=bs.GREY_TXT, lw=1.3, ls="--", label="background markers")
b1.plot([4.2, 4.2], [0.0, 0.88], color=bs.ORANGE_TXT, lw=0.9, ls=":")
b1.text(4.55, 0.38, "nonlinear\nthreshold", ha="left", va="bottom", fontsize=6.0, color=bs.ORANGE_TXT)
b1.set_xlim(-4, 12)
b1.set_ylim(0, 1.24)
b1.set_yticks([0.0, 0.25, 0.50, 0.75, 1.0])
b1.set_xlabel("Mean annual temperature (°C)")
b1.set_ylabel("Cumulative allele turnover")
b1.set_title("Gradient-forest turnover curve", fontsize=8)
b1.legend(frameon=False, fontsize=6.0, loc="upper left")

# Panel (b): Predicted genomic offset vs measured common-garden performance (candidate vs random baseline)
rng = np.random.default_rng(SEED + 19)
off = np.linspace(0.05, 0.90, 22)
perf_cand = 1.05 - 0.68 * off + rng.normal(0, 0.06, len(off))
perf_rand = 0.88 - 0.25 * off + rng.normal(0, 0.09, len(off))
b2.scatter(off, perf_cand, color=bs.BLUE, s=16, alpha=0.80, label="candidate loci")
b2.scatter(off, perf_rand, color=bs.GREY_TXT, marker="^", s=16, alpha=0.65, label="random baseline")
b2.plot([0.05, 0.90], [1.05 - 0.68 * 0.05, 1.05 - 0.68 * 0.90], color=bs.BLUE, lw=1.4)
b2.plot([0.05, 0.90], [0.88 - 0.25 * 0.05, 0.88 - 0.25 * 0.90], color=bs.GREY_TXT, lw=1.1, ls="--")
b2.set_xlim(0.0, 0.98)
b2.set_ylim(0.25, 1.38)
b2.set_xlabel("Predicted genomic offset")
b2.set_ylabel("Common-garden performance")
b2.set_title("Offset validation vs random markers", fontsize=8)
b2.legend(frameon=False, fontsize=6.0, loc="upper right")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig43_2_gea_genomic_offset"))

# ---------------------------------------------------------------- Figure 43.3
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
c1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
c2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): U-shaped evolutionary rescue trajectory vs decline to extinction
t = np.linspace(0, 40, 200)
# Wildtype declines exponentially (r_wt = -0.14); mutant grows (r_m = +0.16)
n_ext = 1e4 * np.exp(-0.14 * t)
n_res_sgv = 1e4 * np.exp(-0.14 * t) + 120.0 * np.exp(0.16 * t)
n_res_mut = 1e4 * np.exp(-0.14 * t) + 18.0 * np.exp(0.16 * t)
c1.semilogy(t, np.minimum(n_res_sgv, 2e4), color=bs.BLUE, lw=1.7, label="rescue (standing var.)")
c1.semilogy(t, np.minimum(n_res_mut, 2e4), color=bs.GREEN_TXT, lw=1.5, ls="--", label="rescue (new mutation)")
c1.semilogy(t, np.maximum(n_ext, 10.0), color=bs.RED, lw=1.5, ls=":", label="extinction (lag)")
c1.plot([25, 25], [10, 1.8e4], color=bs.GREY_TXT, lw=0.8, ls=":")
c1.text(25.6, 35, "yeast salt\n(≤25 gen)", ha="left", va="bottom", fontsize=6.0, color="#444444")
c1.set_xlim(0, 40)
c1.set_ylim(10, 3e5)
c1.set_yticks([1e1, 1e2, 1e3, 1e4, 1e5])
c1.set_xlabel("Generations after shift")
c1.set_ylabel("Population size (log scale)")
c1.set_title("U-shaped rescue vs extinction", fontsize=8)
c1.legend(frameon=False, fontsize=6.0, loc="upper right")

# Panel (b): Rescue probability across ancestral population size and rate of deterioration
logN = np.linspace(3, 8, 150)  # log10(N0)
p_slow = 1.0 / (1.0 + np.exp(-2.2 * (logN - 4.7)))
p_med  = 1.0 / (1.0 + np.exp(-2.2 * (logN - 5.8)))
p_fast = 1.0 / (1.0 + np.exp(-2.2 * (logN - 7.0)))
c2.plot(logN, p_slow, color=bs.BLUE, lw=1.7, label="slow deterioration")
c2.plot(logN, p_med, color=bs.ORANGE_TXT, lw=1.6, ls="--", label="moderate rate")
c2.plot(logN, p_fast, color=bs.RED, lw=1.6, ls="-.", label="rapid / lethal shift")
c2.set_xlim(3, 8)
c2.set_ylim(-0.03, 1.38)
c2.set_yticks([0.0, 0.25, 0.50, 0.75, 1.0])
c2.set_xlabel(r"Ancestral population size ($\log_{10} N_0$)")
c2.set_ylabel("Probability of rescue")
c2.set_title("Population size & rate of change", fontsize=8)
c2.legend(frameon=False, fontsize=6.0, loc="upper left")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig43_3_evolutionary_rescue_trajectories"))
