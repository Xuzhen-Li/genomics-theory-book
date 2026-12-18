"""Chapter 39 figures: viral quasispecies and error catastrophe, error tolerance in the genetic code, and prebiotic chemistry to evolved ribozymes.

Usage: python -B ch39_rna_world_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig39_1 (quasispecies and error catastrophe),
fig39_2 (genetic code error tolerance), fig39_4 (prebiotic chemistry, protocells and polymerase ribozymes).
Figure 39.3 is a published figure and is not drawn by this script.
All three figures are schematics with illustrative values drawn for this book. Not empirical data.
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
GREEN_BG, ORANGE_BG = "#DDF2EC", "#FCEAD7"


def arrow(ax, p, q, pa=None, pb=None, color=None, rad=0.0, style="-|>", lw=0.9, z=5, ms=8):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle=style, mutation_scale=ms, color=color or bs.GREY_TXT,
        lw=lw, connectionstyle="arc3,rad=%s" % rad, patchA=pa, patchB=pb,
        shrinkA=1 if pa is not None else 0, shrinkB=1 if pb is not None else 0,
        zorder=z,
    ))


# ---------------------------------------------------------------- Figure 39.1
fig = plt.figure(figsize=(160 * bs.MM, 76 * bs.MM))
a1 = fig.add_axes([0.095, 0.17, 0.385, 0.70])
a2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

# Panel (a): Master-sequence concentration and infectivity vs mutation rate (Eigen error threshold)
# Exact single-peak Eigen model: x0(mu) = max(0, (sigma * exp(-mu * L) - 1) / (sigma - 1))
# with L = 1000, sigma = 10 -> critical mu_c = ln(10)/1000 = 2.30e-3 per site
mu = np.linspace(0, 4.0, 400)  # in units of 10^-3 per site
L_eff, sigma = 1.0, 10.0
mu_c = np.log(sigma) / L_eff  # 2.3026
master = np.maximum(0.0, (sigma * np.exp(-mu * L_eff) - 1.0) / (sigma - 1.0))
# Illustrative infectivity collapse curve (poliovirus + ribavirin: 9.7x mutagenesis -> 99.3% loss)
inf_x = np.array([0.3, 2.91])  # 9.7-fold increase in mutagenesis
inf_y = np.array([1.0, 0.007])  # 99.3% loss in genome infectivity

a1.plot(mu, master, color=bs.BLUE, lw=1.8, label="master sequence\n(Eigen model)")
a1.axvline(mu_c, color=bs.RED, lw=1.1, ls="--", zorder=2)
a1.axvspan(mu_c, 4.0, color=bs.RED_BG, alpha=0.55, zorder=0)
a1.plot(inf_x, inf_y, "o", color=bs.ORANGE_TXT, ms=5.0, zorder=4, label="poliovirus\ninfectivity")
a1.annotate("ribavirin\n(9.7x mut.,\n-99.3% inf.)", xy=(2.91, 0.04), xytext=(2.85, 0.42),
            ha="center", va="bottom", fontsize=6.0, color=bs.ORANGE_TXT,
            arrowprops=dict(arrowstyle="-|>", color=bs.ORANGE_TXT, lw=0.8, mutation_scale=7))
a1.text(0.15, 0.14, "quasispecies\nmutant cloud", ha="left", va="bottom", fontsize=6.2, color=bs.BLUE)
a1.text(mu_c + 0.08, 0.94, "error\nthreshold", ha="left", va="top", fontsize=6.2, color=bs.RED, fontweight="bold")
a1.set_xlim(0, 4.0)
a1.set_ylim(-0.03, 1.08)
a1.set_xlabel(r"Mutation rate ($\times 10^{-3}$ per site)")
a1.set_ylabel("Master fraction /\nrelative infectivity")
a1.set_title("Quasispecies and error threshold", fontsize=8)
a1.legend(frameon=False, fontsize=6.0, loc="upper right", bbox_to_anchor=(0.56, 0.99), handlelength=1.4)

# Panel (b): Deterministic error catastrophe vs ecological lethal mutagenesis
rng = np.random.default_rng(SEED)
# Illustrative distribution of single-nucleotide mutational fitness effects (poliovirus-like)
# Bimodal: lethal fraction (~0.40 near 0) + deleterious/neutral peak (~0.60 around 0.65-1.0)
dfe = np.concatenate([
    rng.uniform(0.0, 0.05, 400),
    np.clip(rng.normal(0.72, 0.18, 600), 0.08, 1.15),
])
bins = np.linspace(0, 1.15, 28)
a2.hist(dfe, bins=bins, density=True, color=bs.BLUE, alpha=0.55, edgecolor="none")
a2.axvline(1.0, color="#333333", lw=0.9, ls=":")
a2.text(0.10, 9.6, "lethal\nmutants", ha="left", va="top", fontsize=6.2, color=bs.RED)
a2.text(0.97, 9.6, "wild-type\nfitness", ha="right", va="top", fontsize=6.0, color="#333333")
# Conceptual box strictly left of wild-type dotted line (x=1.0)
box = FancyBboxPatch((0.18, 3.55), 0.72, 3.65, boxstyle="round,pad=0.04", fc="#FFFFFF", ec="#555555", lw=0.6, zorder=4)
a2.add_patch(box)
a2.text(0.54, 6.45, "Error catastrophe:", ha="center", va="center", fontsize=6.0, fontweight="bold", color=bs.BLUE, zorder=5)
a2.text(0.54, 5.65, "sequence info. lost", ha="center", va="center", fontsize=6.0, color="#222222", zorder=5)
a2.text(0.54, 4.75, "Lethal mutagenesis:", ha="center", va="center", fontsize=6.0, fontweight="bold", color=bs.RED, zorder=5)
a2.text(0.54, 3.95, "mean R0 < 1 -> extinct", ha="center", va="center", fontsize=6.0, color="#222222", zorder=5)
a2.set_xlim(0, 1.15)
a2.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
a2.set_ylim(0, 10.6)
a2.set_xlabel("Relative fitness of single-nt mutant")
a2.set_ylabel("Density")
a2.set_title("Fitness effects and extinction regimes", fontsize=8)

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig39_1_quasispecies_error_catastrophe"))
print("fig39_1 mu_c", round(float(mu_c), 3), "dfe lethal frac", round(float(np.mean(dfe < 0.05)), 3))

# ---------------------------------------------------------------- Figure 39.2
fig = plt.figure(figsize=(160 * bs.MM, 78 * bs.MM))
b1 = fig.add_axes([0.02, 0.06, 0.48, 0.82])
b2 = fig.add_axes([0.59, 0.17, 0.385, 0.70])

b1.set_xlim(0, 10)
b1.set_ylim(0, 10)
b1.axis("off")
b1.set_xticks([])
b1.set_yticks([])
b1.set_title("Four-column structure of the genetic code", fontsize=8, pad=2)

# 4x4 grid grouped by second codon position (U, C, A, G)
second_bases = ["U", "C", "A", "G"]
first_bases = ["U", "C", "A", "G"]
grid_aa = [
    ["Phe / Leu", "Ser", "Tyr / *", "Cys / * / Trp"],
    ["Leu", "Pro", "His / Gln", "Arg"],
    ["Ile / Met", "Thr", "Asn / Lys", "Ser / Arg"],
    ["Val", "Ala", "Asp / Glu", "Gly"],
]
col_fc = [ORANGE_BG, "#F2F2F2", bs.BLUE_BG, "#F2F2F2"]
col_ec = [bs.ORANGE_TXT, "#555555", bs.BLUE, "#555555"]
col_note = ["hydrophobic", "mixed", "hydrophilic", "mixed"]

gx0, gy0, gw, gh = 1.15, 1.55, 2.1, 1.55
b1.text(5.35, 9.25, "Second codon position", ha="center", va="center", fontsize=6.5, fontweight="bold")
b1.text(0.32, 4.65, "First\nbase", ha="center", va="center", fontsize=6.2, fontweight="bold")

for j, sb in enumerate(second_bases):
    x = gx0 + j * gw
    b1.text(x + gw / 2, 8.55, sb, ha="center", va="center", fontsize=7.0, fontweight="bold", color=col_ec[j])
    b1.text(x + gw / 2, 7.98, col_note[j], ha="center", va="center", fontsize=6.0, color=col_ec[j])
    for i, fb in enumerate(first_bases):
        y = gy0 + (3 - i) * gh
        if j == 0:
            b1.text(0.88, y + gh / 2, fb, ha="center", va="center", fontsize=6.8, fontweight="bold", color="#222222")
        b1.add_patch(Rectangle((x + 0.06, y + 0.06), gw - 0.12, gh - 0.12,
                               fc=col_fc[j], ec=col_ec[j], lw=0.7, zorder=2))
        b1.text(x + gw / 2, y + gh / 2, grid_aa[i][j], ha="center", va="center", fontsize=6.2, color="#111111", zorder=3)

b1.text(5.35, 0.72, "Single-base transitions at pos. 1 or 3 preserve polarity within columns",
        ha="center", va="center", fontsize=6.0, color="#444444")

# Panel (b): Single-base error cost of natural code vs random alternative codes
rng = np.random.default_rng(SEED + 3)
rand_costs = rng.normal(10.5, 1.35, 2000)
nat_cost = 5.5
part_opt = 3.6
bins = np.linspace(2.5, 15.0, 32)
b2.hist(rand_costs, bins=bins, density=True, color=bs.GREY_BAND, edgecolor="#777777", lw=0.4, label="random codes")
b2.axvline(nat_cost, color=bs.BLUE, lw=1.8, label="standard code")
b2.axvline(part_opt, color=bs.GREEN_TXT, lw=1.4, ls="--", label="local optima")
b2.text(nat_cost + 0.18, 0.28, "standard\ncode", ha="left", va="center", fontsize=6.2, color=bs.BLUE, fontweight="bold")
b2.text(part_opt - 0.15, 0.16, "local\noptima", ha="right", va="center", fontsize=6.0, color=bs.GREEN_TXT)
b2.set_xlim(1.2, 15.0)
b2.set_xticks([3, 6, 9, 12, 15])
b2.set_ylim(0, 0.48)
b2.set_xlabel("Weighted single-base error cost")
b2.set_ylabel("Density of\nalternative codes")
b2.set_title("Error cost vs random codes", fontsize=8)
b2.legend(frameon=False, fontsize=6.0, loc="upper right")

fig.text(0.012, 0.92, "a", fontsize=10, fontweight="bold", va="bottom")
fig.text(0.51, 0.92, "b", fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig39_2_genetic_code_error_tolerance"))
print("fig39_2 frac random better than standard", round(float(np.mean(rand_costs <= nat_cost)), 5))

# ---------------------------------------------------------------- Figure 39.4
fig = plt.figure(figsize=(160 * bs.MM, 74 * bs.MM))
axes = [fig.add_axes([0.02 + i * 0.328, 0.06, 0.304, 0.80]) for i in range(3)]
for ax in axes:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])

# Panel (a): Prebiotic nucleotide chemistry
c1, c2, c3 = axes
c1.set_title("Prebiotic chemistry", fontsize=8, pad=2)
f1 = FancyBboxPatch((0.8, 7.6), 8.4, 1.5, boxstyle="round,pad=0.12", fc="#F2F2F2", ec="#444444", lw=0.7, zorder=2)
f2 = FancyBboxPatch((0.8, 4.4), 8.4, 1.7, boxstyle="round,pad=0.12", fc=ORANGE_BG, ec=bs.ORANGE_TXT, lw=0.7, zorder=2)
f3 = FancyBboxPatch((0.8, 1.1), 8.4, 1.8, boxstyle="round,pad=0.12", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.7, zorder=2)
for p in (f1, f2, f3):
    c1.add_patch(p)
c1.text(5.0, 8.35, "Simple feedstocks\n(HCN, H2S, phosphate, UV)", ha="center", va="center", fontsize=6.2, zorder=3)
c1.text(5.0, 5.25, "Cyanosulfidic &\nwet-dry regimes", ha="center", va="center", fontsize=6.2, color=bs.ORANGE_TXT, zorder=3)
c1.text(5.0, 2.0, "Purine & pyrimidine\nribonucleotides + purine\ndeoxyribonucleosides", ha="center", va="center", fontsize=6.0, color=bs.BLUE, zorder=3)
arrow(c1, (5.0, 7.45), (5.0, 6.25), color="#333333")
arrow(c1, (5.0, 4.25), (5.0, 3.05), color=bs.BLUE)

# Panel (b): Non-enzymatic copying in protocells
c2.set_title("Protocell copying", fontsize=8, pad=2)
c2.text(5.0, 9.25, "Fatty-acid / blended vesicle", ha="center", va="center", fontsize=6.1, color=bs.GREEN_TXT, fontweight="bold")
c2.add_patch(Circle((5.0, 5.35), 3.35, fc=GREEN_BG, ec=bs.GREEN_TXT, lw=1.2, zorder=1))
c2.add_patch(Circle((5.0, 5.35), 2.95, fc="#FFFFFF", ec=bs.GREEN_TXT, lw=0.7, ls="--", zorder=2))
# Template and primer strictly inside inner circle
c2.plot([2.8, 7.2], [4.95, 4.95], color="#222222", lw=1.4, zorder=3)
c2.plot([2.8, 4.7], [5.55, 5.55], color=bs.BLUE, lw=1.6, zorder=3)
c2.plot([4.9, 5.95], [5.55, 5.55], color=bs.RED, lw=1.8, zorder=3)
c2.plot([6.15, 7.15], [5.55, 5.55], color=bs.ORANGE_TXT, lw=1.5, zorder=3)
c2.text(5.0, 4.35, "RNA template", ha="center", va="center", fontsize=6.0, color="#222222", zorder=3)
c2.text(3.75, 6.08, "primer", ha="center", va="center", fontsize=6.0, color=bs.BLUE, zorder=3)
c2.text(5.4, 6.95, "imidazolium\ndinucleotide", ha="center", va="center", fontsize=6.0, color=bs.RED, zorder=3)
c2.text(6.8, 6.08, "helper", ha="center", va="center", fontsize=6.0, color=bs.ORANGE_TXT, zorder=3)
c2.text(5.0, 3.45, "citrate-Mg2+", ha="center", va="center", fontsize=6.0, color="#444444", zorder=3)
c2.text(5.0, 0.9, "Non-enzymatic template\ncopying inside vesicles", ha="center", va="center", fontsize=6.2, color="#222222")

# Panel (c): Evolved polymerase ribozymes
c3.set_title("Evolved ribozymes", fontsize=8, pad=2)
m1 = FancyBboxPatch((0.7, 7.3), 8.6, 1.75, boxstyle="round,pad=0.12", fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.7, zorder=2)
m2 = FancyBboxPatch((0.7, 4.25), 8.6, 1.75, boxstyle="round,pad=0.12", fc=ORANGE_BG, ec=bs.ORANGE_TXT, lw=0.7, zorder=2)
m3 = FancyBboxPatch((0.7, 1.15), 8.6, 1.85, boxstyle="round,pad=0.12", fc=GREEN_BG, ec=bs.GREEN_TXT, lw=0.7, zorder=2)
for p in (m1, m2, m3):
    c3.add_patch(p)
c3.text(5.0, 8.18, "Triplet polymerase\n(structured RNA segments)", ha="center", va="center", fontsize=6.0, color=bs.BLUE, zorder=3)
c3.text(5.0, 5.12, "Rolling-circle synthesis\n(viroid-like circular RNA)", ha="center", va="center", fontsize=6.0, color=bs.ORANGE_TXT, zorder=3)
c3.text(5.0, 2.08, "High-fidelity propagation\nof a hammerhead ribozyme", ha="center", va="center", fontsize=6.0, color=bs.GREEN_TXT, zorder=3)
arrow(c3, (5.0, 7.15), (5.0, 6.15), color="#333333")
arrow(c3, (5.0, 4.10), (5.0, 3.15), color="#333333")

for i in range(2):
    fig.patches.append(FancyArrowPatch(
        (0.314 + i * 0.328, 0.48), (0.354 + i * 0.328, 0.48),
        transform=fig.transFigure, arrowstyle="-|>", mutation_scale=9,
        color=bs.GREY_TXT, lw=1.1,
    ))
for x, s in zip((0.012, 0.340, 0.668), "abc"):
    fig.text(x, 0.90, s, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig39_4_prebiotic_chemistry_ribozymes"))
