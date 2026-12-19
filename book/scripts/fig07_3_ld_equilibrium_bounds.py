"""Figure 7.3: two-locus LD equilibrium curves and allele-frequency bounds on r^2.

Usage: python -B fig07_3_ld_equilibrium_bounds.py OUTDIR
No random numbers.

Panel (a) compares three neutral expectations for E[r^2] against the scaled
recombination rate rho = 4 Ne c:
    Ohta-Kimura (1971): (10 + rho) / (22 + 13 rho + rho^2)
    Sved (1971):        1 / (1 + rho)
    finite sample:      Ohta-Kimura + 1/n, for n = 50 and n = 200 haplotypes
The 1/n term is the usual sample-size floor used for observed r^2, not a
new derivation. Curves are theoretical, not fitted to a data set.

Panel (b) plots the allele-frequency upper bound r^2_max(pA, pB) when
|D'| = 1. Lewontin's bounds are
    D_max = min(pA (1-pB), (1-pA) pB)
    D_min = max(-pA pB, -(1-pA)(1-pB))
    r^2_max = max(D_max, -D_min)^2 / (pA (1-pA) pB (1-pB))
r^2 reaches 1 only when the two allele frequencies match. The heatmap uses
pcolormesh so the SVG stays vector-only.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import bookstyle as bs


def ohta_kimura(rho):
    rho = np.asarray(rho, dtype=float)
    return (10.0 + rho) / (22.0 + 13.0 * rho + rho * rho)


def sved(rho):
    rho = np.asarray(rho, dtype=float)
    return 1.0 / (1.0 + rho)


def r2_max(pa, pb):
    pa = np.asarray(pa, dtype=float)
    pb = np.asarray(pb, dtype=float)
    d_max = np.minimum(pa * (1.0 - pb), (1.0 - pa) * pb)
    d_min = np.maximum(-pa * pb, -(1.0 - pa) * (1.0 - pb))
    d_abs = np.maximum(d_max, -d_min)
    denom = pa * (1.0 - pa) * pb * (1.0 - pb)
    return (d_abs * d_abs) / denom


def save_deterministic(fig, path_noext):
    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path_noext)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig07_3_ld_equilibrium_bounds"

    rho = np.logspace(-1.0, 2.0, 400)
    ok = ohta_kimura(rho)
    sv = sved(rho)
    n50 = ok + 1.0 / 50.0
    n200 = ok + 1.0 / 200.0

    print("Figure 7.3a equilibrium E[r^2]")
    for rv in (0.1, 1.0, 5.0, 10.0, 20.0, 50.0, 100.0):
        print(
            "  rho=%6.1f  OK=%.4f  Sved=%.4f  OK+1/50=%.4f  OK+1/200=%.4f"
            % (rv, float(ohta_kimura(rv)), float(sved(rv)), float(ohta_kimura(rv) + 0.02), float(ohta_kimura(rv) + 0.005))
        )

    fig = plt.figure(figsize=(186 * bs.MM, 82 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.30, 0.72])

    ax_a.plot(rho, sv, color=bs.ORANGE, lw=1.5, ls="--", label="Sved 1/(1+rho)")
    ax_a.plot(rho, ok, color=bs.BLUE, lw=1.6, label="Ohta-Kimura")
    ax_a.plot(rho, n50, color=bs.PURPLE, lw=1.3, ls="-.", label="Ohta-Kimura + 1/50")
    ax_a.plot(rho, n200, color=bs.GREEN, lw=1.3, ls=":", label="Ohta-Kimura + 1/200")
    ax_a.axhline(0.02, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_a.axhline(0.005, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_a.set_xscale("log")
    ax_a.set_xlim(0.1, 100)
    ax_a.set_ylim(0.0, 1.02)
    ax_a.set_xticks([0.1, 1, 10, 100])
    ax_a.set_xticklabels(["0.1", "1", "10", "100"])
    ax_a.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_a.minorticks_off()
    ax_a.set_xlabel(r"Scaled recombination $\rho = 4 N_e c$")
    ax_a.set_ylabel(r"Expected $r^{2}$")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7, handlelength=2.4)
    ax_a.text(0.13, 0.055, "sample floors 1/50 and 1/200", fontsize=7, color=bs.GREY_TXT, ha="left", va="bottom")

    grid = np.linspace(0.05, 0.95, 181)
    pa, pb = np.meshgrid(grid, grid)
    z = r2_max(pa, pb)
    cmap = LinearSegmentedColormap.from_list(
        "r2max", ["#F4F1EA", "#9BB7D4", bs.BLUE, "#0B3A5B"]
    )
    filled = ax_b.contourf(grid, grid, z, levels=np.linspace(0.0, 1.0, 11), cmap=cmap, vmin=0.0, vmax=1.0)
    ax_b.contour(grid, grid, z, levels=[0.2, 0.5, 0.8], colors="#222222", linewidths=0.6)
    ax_b.plot([0.05, 0.95], [0.05, 0.95], color=bs.ORANGE, lw=1.0, ls="--")
    ax_b.set_xlim(0.05, 0.95)
    ax_b.set_ylim(0.05, 0.95)
    ax_b.set_xlabel(r"Allele frequency $p_A$")
    ax_b.set_ylabel(r"Allele frequency $p_B$")
    cax = fig.add_axes([0.915, 0.16, 0.018, 0.72])
    cb = fig.colorbar(filled, cax=cax)
    cb.set_label(r"$r^{2}_{\mathrm{max}}$", fontsize=8)
    cb.ax.tick_params(labelsize=7, width=0.5, length=2.5)
    cb.outline.set_linewidth(0.5)
    cb.solids.set_rasterized(False)

    print("Figure 7.3b r^2_max at |D'| = 1")
    for pa_v, pb_v in ((0.50, 0.50), (0.50, 0.10), (0.20, 0.20), (0.80, 0.20), (0.90, 0.50), (0.10, 0.10)):
        print("  pA=%.2f pB=%.2f  r2_max=%.4f" % (pa_v, pb_v, float(r2_max(pa_v, pb_v))))

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.22, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig07_3_ld_equilibrium_bounds")
    save_deterministic(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    print("bookstyle.check", bs.check(fig))
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "<dc:date>" in text:
        raise SystemExit("SVG still contains a date")


if __name__ == "__main__":
    main()
