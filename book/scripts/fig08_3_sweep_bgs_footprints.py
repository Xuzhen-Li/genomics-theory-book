"""Figure 8.3: spatial footprints of a selective sweep versus background selection.

Usage: python -B fig08_3_sweep_bgs_footprints.py OUTDIR
No random numbers. Curves are computed illustrations from documented
approximations, not empirical chromosome scans.

Panel (a). Remaining nucleotide diversity after a completed hard sweep.
Maynard Smith and Haigh (1974) showed that a favourable substitution reduces
heterozygosity at linked neutral sites. With conditioning on fixation, the
same approximation used for Figure 9.4 is
    p_hh(r) = (4 N s)^{- r / s},
    pi(r) / pi_0 = 1 - p_hh(r)^2,
where r is the recombination fraction to the selected site and p_hh is the
frequency of chromosomes that never recombined off the selected background
(Kim and Nielsen 2004; Maynard Smith and Haigh 1974; see
fig09_4_spatial_sweep_signatures.py). Illustrative parameters: 4 N s = 1000,
recombination 1 cM/Mb so r = 10^{-8} per bp, and s = 0.001, 0.01 and 0.05.
Distances are plotted in kb on one side of the target, from 0 to 2500 kb,
where the strongest sweep (s = 0.05) has recovered. An inset shows 0-120 kb
so the narrow trough of the weakest sweep remains visible.

Panel (b). Schematic chromosome tracks on a 20 Mb chromosome with a
centromere at 10 Mb. The recombination-rate profile is a smooth,
deterministic Gaussian dip:
    rho(x) = rho_arm - (rho_arm - rho_cen) * exp(-0.5 * ((x - x_cen) / sigma)^2)
with rho_arm = 3.28 cM/Mb, rho_cen = 0.08 cM/Mb and sigma = 2.2 Mb.

Expected diversity under background selection uses the Figure 8.2 formula
    B = exp(-U / (sh + R (1 - sh))),
with U = 2 L u and R = c L, L = 1 Mb on each side of the focal site, as in
ch08_linked_selection_figures.py. Local recombination is mapped to that map
length by c = rho * 10^{-8} per bp, so R = 0.01 * rho morgans when rho is in
cM/Mb. The middle track uses the gene-dense Figure 8.2 case sh = 0.01,
u = 10^{-8} per bp, U = 0.02, so B falls in the low-recombination window
around the centromere. The bottom track uses a milder baseline, sh = 0.01,
u = 2 * 10^{-9} per bp, U = 0.004, and multiplies that baseline by the
panel (a) hard-sweep recovery for s = 0.05 placed at 4.5 Mb:
    pi(x) / pi_0 = B_mild(x) * [1 - p_hh(r(x))^2].
The figure is labelled as a computed / schematic illustration.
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
plt.rcParams["svg.hashsalt"] = "fig08_3_sweep_bgs_footprints"

FOUR_NS = 1000.0
R_PER_BP = 1e-8
S_VALUES = (0.001, 0.01, 0.05)
S_COLORS = (bs.BLUE, bs.ORANGE, bs.RED)
D_MAX_KB = 2500.0
KB = np.linspace(0.0, D_MAX_KB, 1251)

CHR_LEN_MB = 20.0
X_CEN_MB = 10.0
RHO_ARM = 3.28
RHO_CEN = 0.08
SIGMA_MB = 2.2
X_MB = np.linspace(0.0, CHR_LEN_MB, 1001)

SH = 0.01
U_BGS = 0.02
U_MILD = 0.004
L_MB_WINDOW = 1e6
S_SWEEP = 0.05
X_SWEEP_MB = 4.5


def p_hh(r, s):
    return FOUR_NS ** (-np.asarray(r, dtype=float) / s)


def pi_ratio(r, s):
    p = p_hh(r, s)
    return 1.0 - p ** 2


def rho_of_x(x_mb):
    x_mb = np.asarray(x_mb, dtype=float)
    dip = np.exp(-0.5 * ((x_mb - X_CEN_MB) / SIGMA_MB) ** 2)
    return RHO_ARM - (RHO_ARM - RHO_CEN) * dip


def bgs_B(rho, U, sh=SH):
    """Map local cM/Mb to Figure 8.2 R and return expected diversity."""
    c_per_bp = np.asarray(rho, dtype=float) * 1e-8
    R = c_per_bp * L_MB_WINDOW
    return np.exp(-U / (sh + R * (1.0 - sh)))


R_KB = KB * 1000.0 * R_PER_BP
PI_CURVES = [pi_ratio(R_KB, s) for s in S_VALUES]

RHO = rho_of_x(X_MB)
B_CHR = bgs_B(RHO, U_BGS)
B_MILD = bgs_B(RHO, U_MILD)
DIST_SWEEP_BP = np.abs(X_MB - X_SWEEP_MB) * 1e6
PI_BOTTOM = B_MILD * pi_ratio(DIST_SWEEP_BP * R_PER_BP, S_SWEEP)

print("Figure 8.3 hard-sweep footprint: 4Ns=%.0f, r=%.1e per bp" % (FOUR_NS, R_PER_BP))
for s, curve in zip(S_VALUES, PI_CURVES):
    rec_kb = None
    hit = np.where(curve >= 0.99)[0]
    if len(hit):
        rec_kb = float(KB[hit[0]])
    print(
        "s=%.3f: pi/pi0 at 0 kb %.3f, 50 kb %.3f, 333 kb %.3f, 1667 kb %.3f, 2500 kb %.3f; first >=0.99 at %.1f kb"
        % (
            s,
            float(curve[0]),
            float(np.interp(50.0, KB, curve)),
            float(np.interp(333.0, KB, curve)),
            float(np.interp(1667.0, KB, curve)),
            float(curve[-1]),
            rec_kb if rec_kb is not None else float("nan"),
        )
    )

print(
    "Recombination profile: rho(0 Mb)=%.3f, rho(4.5 Mb)=%.3f, rho(10 Mb)=%.3f, rho(20 Mb)=%.3f cM/Mb"
    % (
        float(rho_of_x(0.0)),
        float(rho_of_x(4.5)),
        float(rho_of_x(10.0)),
        float(rho_of_x(20.0)),
    )
)
print(
    "BGS mapping: c = rho * 1e-8 per bp, R = c * 1e6 = 0.01 * rho; sh=%.2f, U_BGS=%.3f, U_mild=%.3f"
    % (SH, U_BGS, U_MILD)
)
print(
    "BGS track: B at arm %.3f, at sweep site %.3f, at centromere %.3f"
    % (
        float(np.interp(0.0, X_MB, B_CHR)),
        float(np.interp(X_SWEEP_MB, X_MB, B_CHR)),
        float(np.interp(X_CEN_MB, X_MB, B_CHR)),
    )
)
print(
    "Mild baseline + sweep: pi/pi0 at sweep site %.3f, 1 Mb from sweep %.3f, at centromere %.3f, at 18 Mb %.3f"
    % (
        float(np.interp(X_SWEEP_MB, X_MB, PI_BOTTOM)),
        float(np.interp(X_SWEEP_MB + 1.0, X_MB, PI_BOTTOM)),
        float(np.interp(X_CEN_MB, X_MB, PI_BOTTOM)),
        float(np.interp(18.0, X_MB, PI_BOTTOM)),
    )
)

fig = plt.figure(figsize=(170 * bs.MM, 172 * bs.MM))
ax_a = fig.add_axes([0.11, 0.64, 0.84, 0.30])
ax_rho = fig.add_axes([0.11, 0.445, 0.84, 0.125])
ax_bgs = fig.add_axes([0.11, 0.275, 0.84, 0.125])
ax_sw = fig.add_axes([0.11, 0.105, 0.84, 0.125])

for s, curve, col in zip(S_VALUES, PI_CURVES, S_COLORS):
    ax_a.plot(KB, curve, color=col, lw=1.4, label="s = %.3f" % s)
ax_a.axhline(1.0, color=bs.GREY_TXT, lw=0.6, ls="--")
ax_a.set_xlim(0, D_MAX_KB)
ax_a.set_ylim(0, 1.95)
ax_a.set_xticks([0, 500, 1000, 1500, 2000, 2500])
ax_a.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax_a.set_xlabel("Distance from selected site (kb)")
ax_a.set_ylabel("Remaining diversity, pi(r)/pi0")
ax_a.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="lower right",
    bbox_to_anchor=(0.99, 0.04),
    fontsize=7,
)
ax_a.text(
    0.02,
    0.97,
    "Computed hard-sweep recovery; 4Ns = 1000, 1 cM/Mb",
    transform=ax_a.transAxes,
    ha="left",
    va="top",
    fontsize=7,
    color="#000000",
)
ax_a.text(-0.10, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

# Inset: weak and intermediate troughs on a short distance scale.
# Placed in the headroom above the recovered curves.
ax_in = ax_a.inset_axes([0.60, 0.67, 0.27, 0.28])
kb_in = np.linspace(0.0, 120.0, 241)
r_in = kb_in * 1000.0 * R_PER_BP
for s, col in zip(S_VALUES, S_COLORS):
    ax_in.plot(kb_in, pi_ratio(r_in, s), color=col, lw=1.1)
ax_in.set_xlim(0, 120)
ax_in.set_ylim(0, 1.08)
ax_in.set_xticks([0, 40, 80, 120])
ax_in.set_yticks([0, 0.5, 1.0])
ax_in.tick_params(labelsize=7, width=0.5, length=2.0)
ax_in.set_xlabel("0–120 kb", fontsize=7, labelpad=1)
for spine in ax_in.spines.values():
    spine.set_linewidth(0.5)

# Shared chromosome tracks.
for ax in (ax_rho, ax_bgs, ax_sw):
    ax.set_xlim(0, CHR_LEN_MB)
    ax.axvline(X_CEN_MB, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax.axvspan(X_CEN_MB - 0.35, X_CEN_MB + 0.35, color=bs.GREY_LIGHT, lw=0, zorder=0)

ax_rho.plot(X_MB, RHO, color=bs.PURPLE, lw=1.4)
ax_rho.set_ylim(0, 4.4)
ax_rho.set_yticks([0, 1, 2, 3])
ax_rho.set_ylabel("Recombination\n(cM/Mb)")
ax_rho.tick_params(labelbottom=False)
# Place the label to the right of the dotted centromere line so the line
# does not pass through any character. A white bbox keeps the glyphs clear
# of the grey centromere band.
ax_rho.text(
    10.40,
    4.05,
    "centromere",
    ha="left",
    va="top",
    fontsize=7,
    color="#000000",
    bbox=dict(facecolor="white", edgecolor="none", pad=0.4),
    zorder=3,
)
ax_rho.text(
    0.02,
    0.90,
    "Schematic recombination profile",
    transform=ax_rho.transAxes,
    ha="left",
    va="top",
    fontsize=7,
)
ax_rho.text(-0.10, 1.08, "b", transform=ax_rho.transAxes, fontsize=10, fontweight="bold", va="bottom")

ax_bgs.plot(X_MB, B_CHR, color=bs.BLUE, lw=1.4)
ax_bgs.set_ylim(0, 1.18)
ax_bgs.set_yticks([0, 0.5, 1.0])
ax_bgs.set_ylabel("BGS diversity, B")
ax_bgs.tick_params(labelbottom=False)
ax_bgs.text(
    13.6,
    0.78,
    "BGS valley",
    ha="left",
    va="bottom",
    fontsize=7,
    color="#000000",
)
ax_bgs.text(
    0.02,
    0.92,
    "Computed B = exp(-U / (sh + R(1-sh))); U = 0.02, sh = 0.01",
    transform=ax_bgs.transAxes,
    ha="left",
    va="top",
    fontsize=7,
)

ax_sw.plot(X_MB, B_MILD, color=bs.GREY_TXT, lw=1.0, ls="--", label="Milder BGS baseline")
ax_sw.plot(X_MB, PI_BOTTOM, color=bs.RED, lw=1.4, label="Baseline x sweep, s = 0.05")
ax_sw.axvline(X_SWEEP_MB, color=bs.RED, lw=0.6, ls=":")
# Headroom above the recovered curve (~0.91) keeps the legend off the lines.
ax_sw.set_ylim(0, 1.78)
ax_sw.set_yticks([0, 0.5, 1.0])
ax_sw.set_ylabel("Diversity / pi0")
ax_sw.set_xlabel("Chromosome position (Mb); computed / schematic illustration, not empirical data")
ax_sw.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="upper right",
    bbox_to_anchor=(0.99, 0.98),
    fontsize=7,
)
ax_sw.text(X_SWEEP_MB + 0.35, 1.18, "sweep trough", ha="left", va="center", fontsize=7, color="#000000")

fig.text(
    0.11,
    0.975,
    "Computed footprints of a hard sweep and background selection; not a published genome scan",
    fontsize=7,
    ha="left",
    va="top",
)

bs.save(fig, os.path.join(out, "fig08_3_sweep_bgs_footprints"))
print("bookstyle.check", bs.check(fig))
