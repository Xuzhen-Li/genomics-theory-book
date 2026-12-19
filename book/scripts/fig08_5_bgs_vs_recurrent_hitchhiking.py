"""Figure 8.5: background selection versus recurrent hitchhiking.

Usage: python -B fig08_5_bgs_vs_recurrent_hitchhiking.py OUTDIR
No random numbers. Curves are computed illustrations of documented
approximations, not fitted maps from a genome scan.

Panel (a). Deterministic background selection for a neutral site in the
middle of a 2 Mb window, using the Figure 8.2 approximation
    B = exp(-U / (sh + R (1 - sh))),
with U = 2 L u, R = c L and L = 1 Mb on each side. Three cases match
Figure 8.2. B depends on U, sh and local recombination, and in this
approximation it does not depend on Ne.

Panel (b). Remaining diversity after one completed hard sweep,
    p_hh(r) = (4 N s)^{-r/s},
    pi(r) / pi0 = 1 - p_hh(r)^2,
with 4 N s = 1000 and recombination 1 cM/Mb, for s = 0.001, 0.01 and 0.05,
as in Figure 8.3a. The trough widens as s increases.

Panel (c). Population-size scaling of pairwise diversity.
Neutral and background-selection curves remain proportional to N:
    pi_neutral = 4 N mu,
    pi_BGS = 4 N mu B,
with mu = 1e-8 and B equal to the gene-dense Figure 8.2 value at 1 cM/Mb.
A recurrent-hitchhiking illustration uses a constant sweep hazard lambda:
    pi_HH = 4 N mu / (1 + 2 N lambda),
which saturates at 2 mu / lambda as N grows. lambda is an illustrative
hazard, not a fitted Drosophila or human estimate.

Panel (d). Genetic-draft saturation of the same hitchhiking curve for three
constant hazards. The horizontal asymptote of each curve is 2 mu / lambda.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
plt.rcParams["svg.hashsalt"] = "fig08_5_bgs_vs_recurrent_hitchhiking"

L = 1e6
CM = np.logspace(-2, 1, 400)
C_PER_BP = CM * 1e-8
BGS_CASES = [
    ("sh = 0.01, u = 5e-9", 0.01, 5e-9, bs.BLUE, "-"),
    ("sh = 0.001, u = 5e-9", 0.001, 5e-9, bs.ORANGE, "-"),
    ("sh = 0.01, gene-dense, u = 1e-8", 0.01, 1e-8, bs.PURPLE, "--"),
]

FOUR_NS = 1000.0
R_PER_BP = 1e-8
S_VALUES = (0.001, 0.01, 0.05)
S_COLORS = (bs.BLUE, bs.ORANGE, bs.RED)
KB = np.linspace(0.0, 2500.0, 1251)

MU = 1e-8
N_GRID = np.logspace(4, 9, 400)
B_GENEDENSE_1CM = None  # filled after BGS curves are computed
LAMBDA_MAIN = 1e-5
LAMBDA_VALUES = (1e-6, 1e-5, 1e-4)
LAMBDA_COLORS = (bs.BLUE, bs.ORANGE, bs.RED)


def bgs_B(cm, sh, u):
    c = np.asarray(cm, dtype=float) * 1e-8
    U = 2.0 * L * u
    R = c * L
    return np.exp(-U / (sh + R * (1.0 - sh)))


def p_hh(r, s):
    return FOUR_NS ** (-np.asarray(r, dtype=float) / s)


def pi_ratio(r, s):
    p = p_hh(r, s)
    return 1.0 - p ** 2


B_CURVES = [bgs_B(CM, sh, u) for _, sh, u, _, _ in BGS_CASES]
B_GENEDENSE_1CM = float(np.interp(1.0, CM, B_CURVES[2]))
B_WEAK_01 = float(np.interp(0.1, CM, B_CURVES[1]))
B_STRONG_01 = float(np.interp(0.1, CM, B_CURVES[0]))
B_STRONG_1 = float(np.interp(1.0, CM, B_CURVES[0]))
B_STRONG_10 = float(np.interp(10.0, CM, B_CURVES[0]))

R_KB = KB * 1000.0 * R_PER_BP
PI_SWEEP = [pi_ratio(R_KB, s) for s in S_VALUES]

PI_NEUTRAL = 4.0 * N_GRID * MU
PI_BGS = PI_NEUTRAL * B_GENEDENSE_1CM
PI_HH = PI_NEUTRAL / (1.0 + 2.0 * N_GRID * LAMBDA_MAIN)
PI_HH_ASYMPTOTE = 2.0 * MU / LAMBDA_MAIN

print("Figure 8.5 BGS")
for (lab, sh, u, _, _), curve in zip(BGS_CASES, B_CURVES):
    print(
        "%s: B at 0.1 cM/Mb %.3f, at 1 cM/Mb %.3f, at 10 cM/Mb %.3f"
        % (lab, float(np.interp(0.1, CM, curve)), float(np.interp(1.0, CM, curve)), float(np.interp(10.0, CM, curve)))
    )
print("gene-dense B at 1 cM/Mb used in panel c: %.3f" % B_GENEDENSE_1CM)

print("Figure 8.5 hard-sweep recovery, 4Ns=%.0f, 1 cM/Mb" % FOUR_NS)
for s, curve in zip(S_VALUES, PI_SWEEP):
    hit = np.where(curve >= 0.99)[0]
    rec = float(KB[hit[0]]) if len(hit) else float("nan")
    print(
        "s=%.3f: pi/pi0 at 0 kb %.3f, 50 kb %.3f, 333 kb %.3f, 1667 kb %.3f; first >=0.99 at %.1f kb"
        % (
            s,
            float(curve[0]),
            float(np.interp(50.0, KB, curve)),
            float(np.interp(333.0, KB, curve)),
            float(np.interp(1667.0, KB, curve)),
            rec,
        )
    )

print("Figure 8.5 scaling, mu=%.1e" % MU)
for n in (1e4, 1e6, 1e9):
    i = int(np.argmin(np.abs(N_GRID - n)))
    print(
        "N=%.0e: neutral pi %.3e, BGS pi %.3e, HH pi %.3e, HH/neutral %.4f"
        % (n, float(PI_NEUTRAL[i]), float(PI_BGS[i]), float(PI_HH[i]), float(PI_HH[i] / PI_NEUTRAL[i]))
    )
print(
    "HH constant hazard lambda=%.1e: asymptote 2 mu / lambda = %.3e; pi at N=1e9 %.3e"
    % (LAMBDA_MAIN, PI_HH_ASYMPTOTE, float(PI_HH[-1]))
)

print("Figure 8.5 draft saturation")
for lam in LAMBDA_VALUES:
    pi = PI_NEUTRAL / (1.0 + 2.0 * N_GRID * lam)
    print(
        "lambda=%.1e: pi at N=1e4 %.3e, at N=1e6 %.3e, at N=1e9 %.3e; asymptote %.3e; fold change %.2f"
        % (
            lam,
            float(pi[0]),
            float(np.interp(1e6, N_GRID, pi)),
            float(pi[-1]),
            2.0 * MU / lam,
            float(pi[-1] / pi[0]),
        )
    )
print(
    "neutral fold change from N=1e4 to 1e9: %.1f; BGS fold change %.1f"
    % (float(PI_NEUTRAL[-1] / PI_NEUTRAL[0]), float(PI_BGS[-1] / PI_BGS[0]))
)

fig = plt.figure(figsize=(176 * bs.MM, 148 * bs.MM))
ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.34])
ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.34])
ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.34])
ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.34])

for (lab, sh, u, col, ls), curve in zip(BGS_CASES, B_CURVES):
    ax_a.plot(CM, curve, color=col, lw=1.4, ls=ls, label=lab)
ax_a.set_xscale("log")
ax_a.minorticks_off()
ax_a.set_xlim(0.01, 10)
ax_a.set_xticks([0.01, 0.1, 1, 10])
ax_a.set_xticklabels(["0.01", "0.1", "1", "10"])
ax_a.set_ylim(0, 1.28)
ax_a.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax_a.set_xlabel("Local recombination rate (cM/Mb)")
ax_a.set_ylabel("Background-selection diversity, B")
ax_a.legend(frameon=False, loc="upper left", fontsize=7)
ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

for s, curve, col in zip(S_VALUES, PI_SWEEP, S_COLORS):
    ax_b.plot(KB, curve, color=col, lw=1.4, label="s = %.3f" % s)
ax_b.axhline(1.0, color=bs.GREY_TXT, lw=0.6, ls="--")
ax_b.set_xlim(0, 2500)
ax_b.set_ylim(0, 1.22)
ax_b.set_xticks([0, 500, 1000, 1500, 2000, 2500])
ax_b.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax_b.set_xlabel("Distance from selected site (kb)")
ax_b.set_ylabel("Diversity after one hard sweep, pi/pi0")
ax_b.legend(frameon=False, loc="lower right", fontsize=7)
ax_b.text(
    0.02,
    0.97,
    "4Ns = 1000, 1 cM/Mb",
    transform=ax_b.transAxes,
    ha="left",
    va="top",
    fontsize=7,
)
ax_b.text(-0.16, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

ax_c.plot(N_GRID, PI_NEUTRAL, color=bs.RED, lw=1.4, label="Neutral, pi = 4 N mu")
ax_c.plot(N_GRID, PI_BGS, color=bs.BLUE, lw=1.4, label="BGS, pi = 4 N mu B")
ax_c.plot(N_GRID, PI_HH, color=bs.ORANGE, lw=1.4, label="Recurrent hitchhiking")
ax_c.set_xscale("log")
ax_c.set_yscale("log")
ax_c.minorticks_off()
ax_c.set_xlim(1e4, 1e9)
ax_c.set_ylim(5e-5, 80)
ax_c.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_c.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_c.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1e0, 1e1])
ax_c.set_yticklabels(["10^-4", "10^-3", "10^-2", "10^-1", "10^0", "10^1"])
ax_c.set_xlabel("Population size, N")
ax_c.set_ylabel("Pairwise diversity, pi")
ax_c.legend(frameon=False, loc="upper left", fontsize=7)
ax_c.text(-0.16, 1.04, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

for lam, col in zip(LAMBDA_VALUES, LAMBDA_COLORS):
    pi = PI_NEUTRAL / (1.0 + 2.0 * N_GRID * lam)
    ax_d.plot(N_GRID, pi, color=col, lw=1.4, label="lambda = %.0e" % lam)
ax_d.plot(N_GRID, PI_NEUTRAL, color=bs.GREY_TXT, lw=1.0, ls="--", label="Neutral")
ax_d.set_xscale("log")
ax_d.set_yscale("log")
ax_d.minorticks_off()
ax_d.set_xlim(1e4, 1e9)
ax_d.set_ylim(5e-5, 80)
ax_d.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_d.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_d.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1e0, 1e1])
ax_d.set_yticklabels(["10^-4", "10^-3", "10^-2", "10^-1", "10^0", "10^1"])
ax_d.set_xlabel("Population size, N")
ax_d.set_ylabel("Diversity under recurrent hitchhiking")
ax_d.legend(frameon=False, loc="upper left", fontsize=7)
ax_d.text(-0.16, 1.04, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

fig.text(
    0.08,
    0.975,
    "Computed approximations for background selection and recurrent hitchhiking; not a genome scan",
    fontsize=7,
    ha="left",
    va="top",
)

svg_path = os.path.join(out, "fig08_5_bgs_vs_recurrent_hitchhiking")
bs.save(fig, svg_path)
# House requirement for this figure: vector SVG with no raster image and no date stamp.
svg_file = svg_path + ".svg"
svg_text = open(svg_file, encoding="utf-8").read()
svg_text = "\n".join(line for line in svg_text.splitlines() if "<dc:date>" not in line) + "\n"
open(svg_file, "w", encoding="utf-8").write(svg_text)
print("bookstyle.check", bs.check(fig))
