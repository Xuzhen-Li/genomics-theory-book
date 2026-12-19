"""Figure 3.4: Kimura fixation probability and the two neutral identities.

Usage: python -B fig03_3_fixation_neutral_identities.py OUTDIR
No random numbers.

Panel (a) plots the relative fixation probability 2 Ne u of a new diploid
mutation under genic selection,
    u = (1 - exp(-2 s)) / (1 - exp(-4 Ne s)),
against the selection coefficient s, for Ne = 10,000, 100,000 and 1,000,000.
The neutral limit is 2 Ne u = 1. Larger Ne narrows the range of s over which
fixation remains close to the neutral value.
Panel (b) plots the two strict-neutrality identities against Ne:
    substitution rate k = mu, independent of Ne,
    pairwise diversity pi = 4 Ne mu, proportional to Ne,
for mu = 1e-8 per site per generation. The curves are theoretical identities,
not a simulation and not empirical estimates.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

MU = 1.0e-8
NE_FIX = (1.0e4, 1.0e5, 1.0e6)
COLORS = (bs.BLUE, bs.ORANGE, bs.GREEN)
STYLES = ("-", "--", ":")


def fixation_prob(s, ne):
    """Kimura fixation probability of a new diploid mutation."""
    s = np.asarray(s, dtype=float)
    ne = float(ne)
    small = np.abs(s) < 1e-14
    two_s = 2.0 * s
    four_ns = 4.0 * ne * s
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        u = (1.0 - np.exp(-two_s)) / (1.0 - np.exp(-four_ns))
    u = np.where(small, 1.0 / (2.0 * ne), u)
    u = np.where(np.isfinite(u), u, np.where(s > 0.0, np.maximum(2.0 * s, 0.0), 0.0))
    return u


def relative_fixation(s, ne):
    return 2.0 * ne * fixation_prob(s, ne)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig03_3_fixation_neutral_identities"

    s = np.linspace(-8.0e-5, 8.0e-5, 801)
    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.36, 0.72])

    print("Figure 3.4 relative fixation 2 Ne u")
    for ne, col, ls in zip(NE_FIX, COLORS, STYLES):
        y = relative_fixation(s, ne)
        ax_a.plot(s * 1.0e5, np.clip(y, 1.0e-3, None), color=col, ls=ls, lw=1.4, label="Ne = %s" % f"{int(ne):,}")
        for sval in (-1.0e-4, -2.5e-5, 0.0, 2.5e-5, 1.0e-4):
            print(
                "  Ne=%.0e s=%+.1e  2Neu=%.4g"
                % (ne, sval, float(relative_fixation(sval, ne)))
            )

    ax_a.axhline(1.0, color="#333333", lw=0.8, ls="--", zorder=1)
    ax_a.set_yscale("log")
    ax_a.set_xlim(-8.6, 8.6)
    ax_a.set_ylim(4.0e-3, 55.0)
    ax_a.set_xticks([-8, -4, 0, 4, 8])
    ax_a.set_yticks([0.01, 0.1, 1, 10])
    ax_a.set_yticklabels(["0.01", "0.1", "1", "10"])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Selection coefficient s (x 10^-5)")
    ax_a.set_ylabel("Relative fixation probability 2 Ne u")
    ax_a.legend(loc="upper left", frameon=False, fontsize=7, handlelength=2.2)
    ax_a.text(8.1, 1.25, "neutral", ha="right", va="bottom", fontsize=7, color="#333333")

    ne = np.logspace(3, 7, 241)
    pi = 4.0 * ne * MU
    ax_b.plot(ne, pi, color=bs.RED, lw=1.5, label="pi = 4 Ne mu")
    ax_b.axhline(MU, color=bs.BLUE, lw=1.5, label="k = mu")
    print("Figure 3.4 neutral identities, mu = 1e-8")
    for n in (1e3, 1e4, 1e5, 1e6, 1e7):
        print("  Ne=%.0e  k=%.3e  pi=%.3e" % (n, MU, 4.0 * n * MU))

    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlim(7.0e2, 1.4e7)
    ax_b.set_ylim(3.0e-10, 2.0)
    ax_b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_b.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_b.set_yticks([1e-8, 1e-6, 1e-4, 1e-2, 1e-1])
    ax_b.set_yticklabels(["1e-8", "1e-6", "1e-4", "0.01", "0.1"])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Effective population size Ne")
    ax_b.set_ylabel("Rate or diversity per site")
    ax_b.legend(loc="upper left", frameon=False, fontsize=7, handlelength=2.2)

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig03_3_fixation_neutral_identities")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")


if __name__ == "__main__":
    main()
