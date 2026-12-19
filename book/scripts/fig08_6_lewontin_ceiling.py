"""Figure 8.6: Lewontin's paradox and the ceiling of linked selection.

Usage: python -B fig08_6_lewontin_ceiling.py OUTDIR
No random numbers. Panels use published ranges and theoretical curves.
No species points are drawn.

Panel (a). Neutral scaling pi = 4 Nc mu with mu = 1e-8, compared with the
published sequencing ranges of Leffler et al. (2012), autosomal pi from
0.01% to 8.01%, and Buffalo (2021), about 0.01-10%. The observed band is
the Leffler range. Census size is drawn from 1e4 to 1e9.

Panel (b). Genome-wide reduction required to hold diversity flat if neutral
diversity scaled with Nc:
    reduction_required(Nc) = 1 - Nc_ref / Nc
for Nc >= Nc_ref = 1e4. The 70% line is the maximum estimated reduction
reported by Coop (2016) from the Corbett-Detig et al. (2015) estimates.
A 70% reduction leaves 30% of diversity, which is -log10(0.30) orders of
magnitude. One order of magnitude requires a 90% reduction.

Panel (c). A boom-bust census illustration. Census size alternates between
N_low and N_high. Neutral diversity tracks the harmonic mean
    N_h = 2 / (1/N_low + 1/N_high)
rather than the arithmetic mean. Curves show 4 mu N for the arithmetic
mean, the harmonic mean, and a constant low census.

Panel (d). Orders-of-magnitude budget. Leffler span = log10(8.01/0.01).
Buffalo described metazoan diversity as varying by about two orders of
magnitude. The 70% reduction is less than one order of magnitude. The
neutral prediction over Nc = 1e4 to 1e9 is five orders of magnitude.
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
plt.rcParams["svg.hashsalt"] = "fig08_6_lewontin_ceiling"

MU = 1e-8
NC = np.logspace(4, 9, 400)
NC_REF = 1e4
PI_NEUTRAL = 4.0 * NC * MU
LEFFLER_LO = 1.0e-4
LEFFLER_HI = 8.01e-2
BUFFALO_LO = 1.0e-4
BUFFALO_HI = 1.0e-1

REDUCTION_REQUIRED = 1.0 - (NC_REF / NC)
REMAIN_70 = 0.30
ORDERS_70 = float(-np.log10(REMAIN_70))
LEFFLER_FOLD = LEFFLER_HI / LEFFLER_LO
LEFFLER_ORDERS = float(np.log10(LEFFLER_FOLD))
NEUTRAL_ORDERS = float(np.log10(PI_NEUTRAL[-1] / PI_NEUTRAL[0]))

# Boom-bust illustration: half the generations at each census.
N_LOW = 1.0e4
N_HIGH = 1.0e7
N_ARITH = 0.5 * (N_LOW + N_HIGH)
N_HARM = 2.0 / (1.0 / N_LOW + 1.0 / N_HIGH)
PI_ARITH = 4.0 * MU * N_ARITH
PI_HARM = 4.0 * MU * N_HARM
PI_LOW = 4.0 * MU * N_LOW
PI_HIGH = 4.0 * MU * N_HIGH

print("Figure 8.6 neutral scaling, mu=%.1e" % MU)
print(
    "neutral pi at Nc=1e4 %.3e, at Nc=1e6 %.3e, at Nc=1e9 %.3e; fold %.1f; orders %.2f"
    % (
        float(PI_NEUTRAL[0]),
        float(np.interp(1e6, NC, PI_NEUTRAL)),
        float(PI_NEUTRAL[-1]),
        float(PI_NEUTRAL[-1] / PI_NEUTRAL[0]),
        NEUTRAL_ORDERS,
    )
)
print(
    "Leffler 2012 autosomal pi %.2e to %.2e; fold %.1f; orders %.2f"
    % (LEFFLER_LO, LEFFLER_HI, LEFFLER_FOLD, LEFFLER_ORDERS)
)
print("Buffalo 2021 sequencing range drawn as %.1e to %.1e" % (BUFFALO_LO, BUFFALO_HI))
print(
    "required reduction: at Nc=1e4 %.3f, at Nc=1e5 %.3f, at Nc=1e6 %.3f, at Nc=1e9 %.6f"
    % (
        float(REDUCTION_REQUIRED[0]),
        float(np.interp(1e5, NC, REDUCTION_REQUIRED)),
        float(np.interp(1e6, NC, REDUCTION_REQUIRED)),
        float(REDUCTION_REQUIRED[-1]),
    )
)
print(
    "70%% reduction leaves %.2f of diversity, which is %.3f orders of magnitude; 90%% is one order"
    % (REMAIN_70, ORDERS_70)
)
print(
    "boom-bust: N_low %.1e, N_high %.1e, arithmetic %.3e, harmonic %.3e"
    % (N_LOW, N_HIGH, N_ARITH, N_HARM)
)
print(
    "boom-bust pi: low %.3e, high %.3e, arithmetic %.3e, harmonic %.3e; harmonic/arithmetic %.4f"
    % (PI_LOW, PI_HIGH, PI_ARITH, PI_HARM, PI_HARM / PI_ARITH)
)
print(
    "orders budget: neutral %.2f, Leffler %.2f, Buffalo about 2, linked-selection ceiling %.3f"
    % (NEUTRAL_ORDERS, LEFFLER_ORDERS, ORDERS_70)
)

fig = plt.figure(figsize=(176 * bs.MM, 148 * bs.MM))
ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.34])
ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.34])
ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.34])
ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.34])

ax_a.axhspan(LEFFLER_LO, LEFFLER_HI, color=bs.BLUE_BG, lw=0, zorder=1, label="Leffler 2012, 0.01-8.01%")
ax_a.plot(NC, PI_NEUTRAL, color=bs.RED, lw=1.4, zorder=3, label="Neutral, pi = 4 Nc mu")
ax_a.set_xscale("log")
ax_a.set_yscale("log")
ax_a.minorticks_off()
ax_a.set_xlim(1e4, 1e9)
ax_a.set_ylim(5e-5, 120)
ax_a.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_a.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_a.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1e0, 1e1, 1e2])
ax_a.set_yticklabels(["10^-4", "10^-3", "10^-2", "10^-1", "10^0", "10^1", "10^2"])
ax_a.set_xlabel("Census size, Nc")
ax_a.set_ylabel("Pairwise diversity, pi")
ax_a.legend(frameon=False, loc="upper left", fontsize=7)
ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

ax_b.plot(NC, REDUCTION_REQUIRED, color=bs.RED, lw=1.4, ls="--", label="Required to flatten pi")
ax_b.axhline(0.70, color=bs.ORANGE, lw=1.1, ls=":", label="Coop 2016 maximum, 70%")
ax_b.axhline(0.90, color=bs.GREY_TXT, lw=0.8, ls="-.", label="One order of magnitude, 90%")
ax_b.set_xscale("log")
ax_b.minorticks_off()
ax_b.set_xlim(1e4, 1e9)
ax_b.set_ylim(0, 1.42)
ax_b.set_xticks([1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
ax_b.set_xticklabels(["10^4", "10^5", "10^6", "10^7", "10^8", "10^9"])
ax_b.set_yticks([0, 0.25, 0.5, 0.7, 0.9, 1.0])
ax_b.set_xlabel("Census size, Nc")
ax_b.set_ylabel("Genome-wide diversity reduction")
ax_b.legend(frameon=False, loc="upper left", fontsize=7)
ax_b.text(-0.16, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

labels_c = ["Low census\nN = 10^4", "Harmonic\nmean", "Arithmetic\nmean", "High census\nN = 10^7"]
vals_c = [PI_LOW, PI_HARM, PI_ARITH, PI_HIGH]
cols_c = [bs.BLUE, bs.GREEN, bs.ORANGE, bs.RED]
x_c = np.arange(len(vals_c))
ax_c.bar(x_c, vals_c, color=cols_c, width=0.72, zorder=2)
ax_c.set_yscale("log")
ax_c.set_xticks(x_c)
ax_c.set_xticklabels(labels_c)
ax_c.set_ylim(1e-4, 2.2)
ax_c.set_ylabel("Neutral diversity, pi = 4 mu N")
ax_c.set_xlabel("Boom-bust illustration; half the generations at each census")
for x, v in zip(x_c, vals_c):
    ax_c.text(x, v * 1.22, "%.3e" % v, ha="center", va="bottom", fontsize=7)
ax_c.text(-0.16, 1.04, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

labels_d = [
    "Neutral Nc\n10^4 to 10^9",
    "Leffler 2012\npi span",
    "Buffalo 2021\nabout 2 orders",
    "70% reduction\nceiling",
]
vals_d = [NEUTRAL_ORDERS, LEFFLER_ORDERS, 2.0, ORDERS_70]
# The Buffalo bar is a published approximate span, not a recomputed fold.
cols_d = [bs.RED, bs.BLUE, bs.PURPLE, bs.ORANGE]
x_d = np.arange(len(vals_d))
ax_d.bar(x_d, vals_d, color=cols_d, width=0.72, zorder=2)
ax_d.set_xticks(x_d)
ax_d.set_xticklabels(labels_d)
ax_d.set_ylim(0, 6.2)
ax_d.set_ylabel("Orders of magnitude")
ax_d.set_xlabel("Published ranges and the linked-selection ceiling")
d_labels = ["%.2f" % NEUTRAL_ORDERS, "%.2f" % LEFFLER_ORDERS, "about 2", "%.3f" % ORDERS_70]
for x, v, lab in zip(x_d, vals_d, d_labels):
    ax_d.text(x, v + 0.12, lab, ha="center", va="bottom", fontsize=7)
ax_d.text(-0.16, 1.04, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

fig.text(
    0.08,
    0.975,
    "Published diversity ranges and theoretical ceilings; no species points are drawn",
    fontsize=7,
    ha="left",
    va="top",
)

svg_path = os.path.join(out, "fig08_6_lewontin_ceiling")
bs.save(fig, svg_path)
svg_file = svg_path + ".svg"
svg_text = open(svg_file, encoding="utf-8").read()
svg_text = "\n".join(line for line in svg_text.splitlines() if "<dc:date>" not in line) + "\n"
open(svg_file, "w", encoding="utf-8").write(svg_text)
print("bookstyle.check", bs.check(fig))
