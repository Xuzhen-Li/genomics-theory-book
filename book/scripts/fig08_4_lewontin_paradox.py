"""Figure 8.4: Lewontin's paradox and the limited genome-wide reach of linked selection.

Usage: python -B fig08_4_lewontin_paradox.py OUTDIR
No random numbers. Both panels are schematic illustrations of published
arguments, not new data and not a plot of real species.

Panel (a). Log-log schematic of pairwise diversity pi versus census size Nc.
Under the neutral expectation, pi is proportional to Nc, drawn as a straight
line of slope 1. Buffalo (2021) reported that metazoan diversity varies by
only about two orders of magnitude while population sizes vary over several.
Leffler et al. (2012) reported sequencing estimates of pi across taxa of
about 0.01-10%. Those published ranges set the axis context. The observed
band is a shallow schematic spanning about two orders of magnitude in pi
while Nc spans five orders of magnitude. No species points are drawn.
The gap between the neutral line and the shallow band is annotated as
Lewontin's paradox.

Panel (b). Schematic genome-wide diversity reduction versus census size.
Corbett-Detig, Hartl and Sackton (2015) estimated larger reductions in
species with larger census size. Coop (2016) reanalysed those estimates and
noted that even the maximum estimated genome-wide reduction (70%) is less
than one order of magnitude, whereas explaining the paradox would require
reductions that vary over several orders of magnitude. The solid curve is a
modest reduction that rises with Nc and stays well below 90%. The dashed
curve is the reduction required to hold diversity flat when neutral
diversity would otherwise scale with Nc:
    reduction_required(Nc) = 1 - Nc_ref / Nc
for Nc >= Nc_ref. The 70% line marks the published maximum from the Coop
reanalysis, not a fitted point from a new analysis.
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
plt.rcParams["svg.hashsalt"] = "fig08_4_lewontin_paradox"

NC = np.logspace(4, 9, 400)
NC_REF = 1.0e4
# Shallow observed band spanning about two orders of magnitude in pi.
PI_OBS_MID = 2.0e-3 * (NC / NC_REF) ** 0.28
PI_OBS_LO = 0.45 * PI_OBS_MID
PI_OBS_HI = 2.20 * PI_OBS_MID
# Neutral schematic: pi proportional to Nc, anchored to the observed
# midpoint at the low-Nc end so the gap opens as census size grows.
PI_NEUTRAL = float(PI_OBS_MID[0]) * (NC / NC_REF)

# Modest linked-selection reduction: rises with Nc, stays well below 90%
# and below the 70% published maximum.
REDUCTION_MODEST = 0.10 + 0.52 * (np.log10(NC) - 4.0) / 5.0
# Reduction required to flatten diversity if the neutral value scales with Nc.
REDUCTION_REQUIRED = 1.0 - (NC_REF / NC)

print("Figure 8.4 schematic census-size range: Nc = 1e4 to 1e9")
print(
    "Neutral pi: at Nc=1e4 %.3e, at Nc=1e6 %.3e, at Nc=1e9 %.3e; fold change %.1f"
    % (
        float(PI_NEUTRAL[0]),
        float(np.interp(1e6, NC, PI_NEUTRAL)),
        float(PI_NEUTRAL[-1]),
        float(PI_NEUTRAL[-1] / PI_NEUTRAL[0]),
    )
)
print(
    "Observed band: pi_lo at 1e4 %.3e, pi_hi at 1e9 %.3e; span %.2f orders"
    % (
        float(PI_OBS_LO[0]),
        float(PI_OBS_HI[-1]),
        float(np.log10(PI_OBS_HI[-1] / PI_OBS_LO[0])),
    )
)
print(
    "Leffler 2012 axis context: pi = 0.01%% to 10%% = %.1e to %.1e"
    % (1e-4, 1e-1)
)
print(
    "Modest reduction: at Nc=1e4 %.3f, at Nc=1e6 %.3f, at Nc=1e9 %.3f; max %.3f"
    % (
        float(REDUCTION_MODEST[0]),
        float(np.interp(1e6, NC, REDUCTION_MODEST)),
        float(REDUCTION_MODEST[-1]),
        float(REDUCTION_MODEST.max()),
    )
)
print(
    "Required reduction: at Nc=1e4 %.3f, at Nc=1e5 %.3f, at Nc=1e6 %.3f, at Nc=1e9 %.6f"
    % (
        float(REDUCTION_REQUIRED[0]),
        float(np.interp(1e5, NC, REDUCTION_REQUIRED)),
        float(np.interp(1e6, NC, REDUCTION_REQUIRED)),
        float(REDUCTION_REQUIRED[-1]),
    )
)
print("Coop 2016 published maximum reduction marked at 0.70; one order of magnitude is 0.90")
print(
    "Remaining diversity after 70%% reduction: %.2f, which is %.2f orders of magnitude"
    % (0.30, float(-np.log10(0.30)))
)

fig = plt.figure(figsize=(176 * bs.MM, 108 * bs.MM))
ax_a = fig.add_axes([0.09, 0.16, 0.40, 0.72])
ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.72])

ax_a.axhspan(1e-4, 1e-1, color=bs.GREY_LIGHT, lw=0, zorder=0)
ax_a.fill_between(NC, PI_OBS_LO, PI_OBS_HI, color=bs.BLUE_BG, lw=0, zorder=1, label="Observed range")
ax_a.plot(NC, PI_OBS_MID, color=bs.BLUE, lw=1.4, zorder=2, label="Observed scaling")
ax_a.plot(NC, PI_NEUTRAL, color=bs.RED, lw=1.4, zorder=3, label="Neutral scaling")
ax_a.set_xscale("log")
ax_a.set_yscale("log")
ax_a.set_xlim(1e4, 1e9)
ax_a.set_ylim(1e-4, 80)
ax_a.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_a.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1e0, 1e1])
ax_a.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_a.set_yticklabels(["10^-4", "10^-3", "10^-2", "10^-1", "10^0", "10^1"])
ax_a.minorticks_off()
ax_a.set_xlabel("Census size, Nc")
ax_a.set_ylabel("Pairwise diversity, pi")
ax_a.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="upper left",
    bbox_to_anchor=(0.02, 0.98),
    fontsize=7,
)
ax_a.text(
    8.0e6,
    0.28,
    "Lewontin's\nparadox",
    ha="center",
    va="center",
    fontsize=7,
    color="#000000",
)
ax_a.text(
    0.98,
    0.04,
    "Neutral: pi proportional to Nc\nLeffler 2012 pi ~ 0.01-10%",
    transform=ax_a.transAxes,
    ha="right",
    va="bottom",
    fontsize=7,
    color="#000000",
)
ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

ax_b.plot(NC, REDUCTION_MODEST, color=bs.BLUE, lw=1.4, label="Modest linked-selection reduction")
ax_b.plot(
    NC,
    REDUCTION_REQUIRED,
    color=bs.RED,
    lw=1.4,
    ls="--",
    label="Required to flatten pi",
)
ax_b.axhline(0.70, color=bs.ORANGE, lw=1.0, ls=":", label="Coop 2016 published maximum, 70%")
ax_b.axhline(0.90, color=bs.GREY_TXT, lw=0.7, ls="-.")
ax_b.set_xscale("log")
ax_b.set_xlim(1e4, 1e9)
# Headroom above the required-reduction plateau keeps the legend off every curve.
ax_b.set_ylim(0, 1.58)
ax_b.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_b.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_b.minorticks_off()
ax_b.set_yticks([0, 0.25, 0.5, 0.7, 0.9, 1.0])
ax_b.set_xlabel("Census size, Nc")
ax_b.set_ylabel("Genome-wide diversity reduction")
ax_b.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="upper right",
    bbox_to_anchor=(0.99, 0.98),
    fontsize=7,
)
ax_b.text(
    3.0e7,
    0.935,
    "one order of magnitude",
    ha="center",
    va="bottom",
    fontsize=7,
    color="#000000",
)
ax_b.text(
    2.5e6,
    0.58,
    "Schematic of published arguments;\nnot a new comparative analysis",
    ha="center",
    va="center",
    fontsize=7,
    color="#000000",
)
ax_b.text(-0.16, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

fig.text(
    0.09,
    0.965,
    "Schematic illustrations of published arguments; not species data",
    fontsize=7,
    ha="left",
    va="top",
)

bs.save(fig, os.path.join(out, "fig08_4_lewontin_paradox"))
print("bookstyle.check", bs.check(fig))
