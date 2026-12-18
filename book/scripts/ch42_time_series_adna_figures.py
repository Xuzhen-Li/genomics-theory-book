"""Chapter 42 figures: allele-frequency trajectories under drift/sweeps/polygenic adaptation, ancient Eurasian time series, and polygenic height stratification.

Usage: python -B ch42_time_series_adna_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig42_1 (drift vs selection vs redundant polygenic),
fig42_2 (ancient Eurasian time series & Neanderthal ancestry), fig42_3 (polygenic height stratification).
Figure 42.4 is a published figure and is not drawn by this script.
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

# ---------------------------------------------------------------- Figure 42.1
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
a1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
a2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

rng = np.random.default_rng(SEED)
gens = np.arange(0, 61)

# Panel (a): Neutral drift vs directional selection (Wright-Fisher simulation, Ne=200)
Ne = 200
for i in range(6):
    p = 0.25
    traj = [p]
    for _ in range(60):
        p = rng.binomial(2 * Ne, p) / (2 * Ne)
        traj.append(p)
    a1.plot(gens, traj, color=bs.GREY_BAND, lw=0.95, zorder=2, label="neutral drift" if i == 0 else None)

for i in range(3):
    p = 0.12
    s_sel = 0.08
    traj = [p]
    for _ in range(60):
        p_exp = p * (1 + s_sel) / (1 + p * s_sel)
        p = rng.binomial(2 * Ne, np.clip(p_exp, 0, 1)) / (2 * Ne)
        traj.append(p)
    a1.plot(gens, traj, color=bs.BLUE, lw=1.4, zorder=4, label="directional selection" if i == 0 else None)

a1.set_xlim(0, 60)
a1.set_ylim(-0.02, 1.22)
a1.set_yticks([0.0, 0.25, 0.50, 0.75, 1.0])
a1.set_xlabel("Generation")
a1.set_ylabel("Allele frequency")
a1.set_title("Neutral drift vs directional selection", fontsize=8)
a1.legend(frameon=False, fontsize=6.2, loc="upper left")

# Panel (b): Parallel sweep across replicates vs replicate-specific rises (polygenic redundancy)
t_rep = np.linspace(0, 60, 61)
# Parallel locus (rises in all 3 replicates)
for i, shift in enumerate((-0.02, 0.0, 0.02)):
    y_par = 1.0 / (1.0 + np.exp(-0.11 * (t_rep - 26 + shift * 80)))
    a2.plot(t_rep, y_par, color=bs.BLUE, lw=1.4, alpha=0.85,
            label="parallel locus (all reps)" if i == 0 else None)
# Redundant polygenic locus (rises strongly only in replicate 1, stays low in reps 2 & 3)
y_red1 = 0.10 + 0.52 / (1.0 + np.exp(-0.13 * (t_rep - 30)))
y_red2 = 0.10 + 0.04 * np.sin(t_rep / 12.0) + 0.02
y_red3 = 0.11 - 0.03 * np.sin(t_rep / 10.0) + 0.01
a2.plot(t_rep, y_red1, color=bs.ORANGE_TXT, lw=1.5, ls="--", label="redundant locus (rep 1 only)")
a2.plot(t_rep, y_red2, color=bs.ORANGE_TXT, lw=1.0, ls=":", alpha=0.85, label="same locus (reps 2–3)")
a2.plot(t_rep, y_red3, color=bs.ORANGE_TXT, lw=1.0, ls=":", alpha=0.85)

a2.set_xlim(0, 60)
a2.set_ylim(-0.02, 1.32)
a2.set_yticks([0.0, 0.25, 0.50, 0.75, 1.0])
a2.set_xlabel("Generation")
a2.set_ylabel("Allele frequency")
a2.set_title("Parallelism vs genetic redundancy", fontsize=8)
a2.legend(frameon=False, fontsize=6.0, loc="upper left")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig42_1_allele_freq_trajectories"))

# ---------------------------------------------------------------- Figure 42.2
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
b1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
b2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): Allele-frequency trajectories in West Eurasians 6500-300 BC (diet, pigmentation, immunity)
yrs_bc = np.linspace(6500, 300, 120)
# Illustrative trajectories matching Mathieson et al. 2015 qualitative patterns
slc24a5 = 0.25 + 0.73 / (1.0 + np.exp((yrs_bc - 4800) / 700.0))
fads1 = 0.18 + 0.45 / (1.0 + np.exp((yrs_bc - 3200) / 900.0))
lct = 0.01 + 0.42 / (1.0 + np.exp((yrs_bc - 1200) / 600.0))
b1.plot(yrs_bc, slc24a5, color=bs.BLUE, lw=1.6, label="pigmentation (SLC24A5)")
b1.plot(yrs_bc, fads1, color=bs.GREEN_TXT, lw=1.6, ls="--", label="diet / lipids (FADS1)")
b1.plot(yrs_bc, lct, color=bs.ORANGE_TXT, lw=1.6, ls="-.", label="lactase (LCT)")
b1.set_xlim(6600, 200)  # time flows left -> right (6500 BC to 300 BC)
b1.set_ylim(-0.02, 1.38)
b1.set_yticks([0.0, 0.25, 0.50, 0.75, 1.0])
b1.set_xlabel("Time (years BC)")
b1.set_ylabel("Derived allele frequency")
b1.set_title("West Eurasian selection (6500–300 BC)", fontsize=8)
b1.legend(frameon=False, fontsize=6.0, loc="upper left")

# Panel (b): Decline in Neanderthal ancestry from 3-6% to ~2% across 51 Eurasians (~45-7 ka)
rng = np.random.default_rng(SEED + 11)
ages_ka = np.linspace(45, 7, 51)
trend = 2.0 + 2.8 * ((ages_ka - 7.0) / 38.0) ** 1.35
obs = np.clip(trend + rng.normal(0, 0.48, len(ages_ka)), 1.3, 6.2)
b2.scatter(ages_ka, obs, color=bs.BLUE, s=13, alpha=0.65, label="51 ancient Eurasians")
b2.plot(ages_ka, trend, color=bs.RED, lw=1.6, label="purifying-selection decline")
b2.axhline(2.0, color=bs.GREY_TXT, lw=0.9, ls=":")
b2.text(45.5, 1.72, "~2% modern", ha="left", va="top", fontsize=6.0, color="#444444")
b2.set_xlim(47, 5)
b2.set_xticks([45, 35, 25, 15, 7])
b2.set_ylim(0.8, 7.6)
b2.set_xlabel("Sample age (kyr BP)")
b2.set_ylabel("Neanderthal ancestry (%)")
b2.set_title("Neanderthal ancestry decline (45–7 ka)", fontsize=8)
b2.legend(frameon=False, fontsize=6.0, loc="upper right")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig42_2_ancient_eurasian_time_series"))

# ---------------------------------------------------------------- Figure 42.3
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
c1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
c2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): GIANT vs UK Biobank polygenic height selection signal across SNP inclusion thresholds
x_lbls = ["Top hits\n(p<1e-8)", "Moderate\n(p<1e-4)", "Many SNPs\n(p<0.01)"]
x = np.arange(len(x_lbls))
w = 0.34
giant_z = [2.8, 4.6, 6.2]
ukb_z = [0.7, 0.4, 0.2]
c1.bar(x - w / 2, giant_z, width=w, color=bs.RED, alpha=0.85, label="GIANT meta-analysis")
c1.bar(x + w / 2, ukb_z, width=w, color=bs.BLUE, label="UK Biobank (controlled)")
c1.axhline(1.96, color="#444444", lw=0.8, ls="--")
c1.text(0.0, 2.15, "p = 0.05", ha="left", va="bottom", fontsize=6.0, color="#444444")
c1.set_xticks(x)
c1.set_xticklabels(x_lbls, fontsize=6.2)
c1.set_ylim(0, 8.6)
c1.set_ylabel("North–south polygenic\nselection Z-score")
c1.set_title("Stratification bias in GIANT vs UKB", fontsize=8)
c1.legend(frameon=False, fontsize=6.0, loc="upper left")

# Panel (b): Ancestry-specific polygenic height predictions across prehistoric ancestries (>1,600 ancient + >400k UKB)
anc = ["WHG", "Anatolian\nNeolithic", "Steppe\n(Yamnaya)"]
pgs = [-0.45, -0.35, 0.58]
err = [0.16, 0.12, 0.14]
cols = [bs.GREY_TXT, bs.ORANGE_TXT, bs.BLUE]
x2 = np.arange(len(anc))
c2.bar(x2, pgs, yerr=err, width=0.50, color=cols, capsize=3, error_kw=dict(lw=0.9, ecolor="#222222"))
c2.axhline(0.0, color="#333333", lw=0.7)
c2.set_xticks(x2)
c2.set_xticklabels(anc, fontsize=6.5)
c2.set_ylim(-0.95, 1.05)
c2.set_ylabel("Ancestry-specific\npolygenic height (SD)")
c2.set_title("Ancestry-specific height predictions", fontsize=8)
c2.text(1.0, 0.88, ">1,600 imputed ancient +\n>400,000 UKB genomes", ha="center", va="top", fontsize=6.0, color="#444444")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig42_3_polygenic_height_stratification"))
