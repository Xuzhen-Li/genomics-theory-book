"""Figure 6.4: schematic decay of an apparent molecular rate with calibration age.

Usage: python -B fig06_4_time_dependent_rates.py OUTDIR
No random numbers.

Panel (a) draws a vertically translated exponential decay,
    rate(t) = r_inf + (r_0 - r_inf) * exp(-t / tau),
with r_0 = 8, r_inf = 1 and tau = 1.2, in arbitrary rate units. The curve
illustrates the decline from a high short-term rate to a lower long-term
rate described by Ho et al. (2005, 2011). It is not fitted to their data.
Panel (b) shows the dating error that follows if a short-term rate is
applied to a deep split, or a long-term rate to a recent split.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

R0 = 8.0
RINF = 1.0
TAU = 1.2


def rate_at(t):
    t = np.asarray(t, dtype=float)
    return RINF + (R0 - RINF) * np.exp(-t / TAU)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig06_4_time_dependent_rates"

    t = np.linspace(0.0, 8.0, 321)
    r = rate_at(t)
    print("Figure 6.4 schematic rate decay")
    for tv in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0):
        print("  t=%.1f rate=%.3f" % (tv, float(rate_at(tv))))

    fig = plt.figure(figsize=(186 * bs.MM, 82 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.38, 0.70])
    ax_b = fig.add_axes([0.68, 0.16, 0.28, 0.70])

    ax_a.plot(t, r, color=bs.BLUE, lw=1.6, zorder=3)
    ax_a.axhline(RINF, color="#333333", lw=0.8, ls="--", zorder=2)
    ax_a.set_xlim(0, 8)
    ax_a.set_ylim(0, 9.2)
    ax_a.set_xlabel("Calibration age (arbitrary units)")
    ax_a.set_ylabel("Apparent rate (arbitrary units)")
    ax_a.text(4.6, RINF + 0.28, "long-term rate", fontsize=7, color="#333333", ha="left", va="bottom")
    ax_a.text(0.25, 7.55, "short-term rate", fontsize=7, color=bs.BLUE, ha="left", va="bottom")

    # Dating illustration: true age 4, true long-term distance proportional to 4 * RINF.
    # Using the short-term rate underestimates age; using the long-term rate on a
    # recent split overestimates age. Values are schematic.
    true_recent = 0.4
    true_deep = 4.0
    short_on_deep = true_deep * RINF / float(rate_at(0.2))
    long_on_recent = true_recent * float(rate_at(0.2)) / RINF
    rows = [
        ("True recent age", true_recent, bs.GREY_TXT),
        ("Long-term rate\napplied to recent split", long_on_recent, bs.ORANGE),
        ("True deep age", true_deep, bs.GREY_TXT),
        ("Short-term rate\napplied to deep split", short_on_deep, bs.BLUE),
    ]
    print("  schematic dates recent %.3f deep-with-short-rate %.3f recent-with-long-rate %.3f" % (
        true_recent, short_on_deep, long_on_recent))
    y = [3, 2, 1, 0]
    ax_b.barh(y, [row[1] for row in rows], color=[row[2] for row in rows], height=0.62, zorder=2)
    ax_b.set_yticks(y)
    ax_b.set_yticklabels([row[0] for row in rows])
    ax_b.set_xlabel("Inferred age (arbitrary units)")
    ax_b.set_xlim(0, 5.6)
    ax_b.set_ylim(-0.55, 3.55)
    for yi, row in zip(y, rows):
        ax_b.text(row[1] + 0.10, yi, "%.2f" % row[1], va="center", ha="left", fontsize=7, color="#000000")

    ax_a.text(-0.14, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.55, 1.05, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig06_4_time_dependent_rates")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    if "<dc:date>" in text:
        text = text.replace(
            text.split("<dc:date>")[1].split("</dc:date>")[0],
            "2026-12-19T00:00:00",
        )
        open(svg, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
