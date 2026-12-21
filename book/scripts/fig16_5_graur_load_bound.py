"""Figure 16.5: Graur-style mutational-load upper bound on the functional fraction.

Usage: python -B fig16_5_graur_load_bound.py OUTDIR
No random numbers.

Haploid genome size G = 3.1e9 bp. Primary point-mutation rate
mu = 1.2e-8 per bp per generation, matching Figure 16.2. A diploid
zygote receives U = 2 * G * f * mu * p new deleterious mutations,
where f is the functional fraction and p is the share of mutations in
functional DNA that are deleterious.

Under multiplicative selection, mean fitness is W = exp(-U)
(Haldane-Muller). Required mean fertility is
    F_min = 2 / W = 2 * exp(U).
When every mutation in functional DNA is deleterious (p = 1),
    F_min = 2 * exp(2 * G * f * mu).

Under synergistic truncation selection, fitness is 1 if the zygote
carries at most T new deleterious mutations and 0 otherwise. New
mutations are counted as Poisson with mean U, so
    W = P(K <= T) and F_min = 2 / W.

Graur (2017) published a 25% ceiling; the 2019 corrigendum revised
that published ceiling to 15%. Those two numbers are drawn as
published markers. They are not recomputed here: Graur used a
diploid genome of 6.114e9 nt, a deleterious-rate grid, and a
replacement-fertility cap of 2 per person.

The 8.2-10.7% band is the Rands et al. (2014) 8.2% constraint
estimate and the Zoonomia 10.7% lower bound. ENCODE 2012 assigned
biochemical activity to 80% of the genome.
"""
import math
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

G = 3.1e9
MU = 1.2e-8
MU_VALUES = (1.0e-8, 1.2e-8, 1.5e-8)
P_VALUES = (1.0, 0.2, 0.1, 0.05)
F_KEYS = (0.082, 0.107, 0.15, 0.25, 0.80)
RANDS = 0.082
ZOONOMIA = 0.107
GRAUR_2017 = 0.25
GRAUR_2019 = 0.15
ENCODE_2012 = 0.80
T_VALUES = (5, 10, 20)
F_GRID = np.linspace(0.0, 0.30, 301)

P_CURVES = (
    (1.0, bs.RED, "-", "p = 1"),
    (0.2, bs.ORANGE, "--", "p = 0.2"),
    (0.1, bs.BLUE, "-.", "p = 0.1"),
    (0.05, bs.GREEN, ":", "p = 0.05"),
)
MU_CURVES = (
    (1.0e-8, bs.BLUE, "--", "mu = 1.0e-8"),
    (1.2e-8, bs.RED, "-", "mu = 1.2e-8"),
    (1.5e-8, bs.ORANGE, "-.", "mu = 1.5e-8"),
)
LOG_YTICKS = [1.0e1, 1.0e2, 1.0e4, 1.0e6, 1.0e8, 1.0e10]
LOG_YLABELS = ["1e1", "1e2", "1e4", "1e6", "1e8", "1e10"]
T_CURVES = (
    (5, bs.ORANGE, "--", "truncation, T = 5"),
    (10, bs.BLUE, "-.", "truncation, T = 10"),
    (20, bs.GREEN, ":", "truncation, T = 20"),
)


def deleterious_count(f, mu, p):
    return 2.0 * G * f * mu * p


def f_min_multiplicative(f, mu, p):
    return 2.0 * np.exp(deleterious_count(f, mu, p))


def poisson_cdf(k, lam):
    """P(K <= k) for K ~ Poisson(lam). Deterministic series."""
    lam = float(lam)
    if lam <= 0.0:
        return 1.0
    if k < 0:
        return 0.0
    term = math.exp(-lam)
    total = term
    for i in range(1, int(k) + 1):
        term *= lam / i
        total += term
        if total >= 1.0:
            return 1.0
    return total


def w_truncation(f, mu, p, threshold):
    u = float(deleterious_count(f, mu, p))
    return poisson_cdf(threshold, u)


def f_min_truncation(f, mu, p, threshold):
    w = w_truncation(f, mu, p, threshold)
    if w <= 0.0:
        return float("inf")
    return 2.0 / w


def mark_constraint_band(ax):
    ax.axvspan(RANDS * 100.0, ZOONOMIA * 100.0, color=bs.BLUE_BG, lw=0, zorder=0)
    ax.axvline(RANDS * 100.0, color=bs.GREEN_TXT, lw=0.8, ls="--", zorder=1)
    ax.axvline(ZOONOMIA * 100.0, color=bs.BLUE, lw=0.8, ls="--", zorder=1)
    ax.axvline(GRAUR_2019 * 100.0, color=bs.RED, lw=0.8, ls=":", zorder=1)
    ax.axvline(GRAUR_2017 * 100.0, color=bs.PURPLE, lw=0.8, ls=":", zorder=1)


def save_checked(fig, path_noext):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    bs.save(fig, path_noext)
    svg_file = path_noext + ".svg"
    svg_text = open(svg_file, encoding="utf-8").read()
    svg_text = "\n".join(line for line in svg_text.splitlines() if "<dc:date>" not in line) + "\n"
    open(svg_file, "w", encoding="utf-8").write(svg_text)
    n_img = svg_text.count("<image")
    n_date = svg_text.count("<dc:date>") + svg_text.count("dc:date")
    print("svg image count", n_img)
    print("svg dc:date count", n_date)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if n_date:
        raise SystemExit("SVG still contains a date")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig16_5_graur_load_bound"
    plt.rcParams["font.size"] = 7
    plt.rcParams["axes.labelsize"] = 8
    plt.rcParams["xtick.labelsize"] = 7
    plt.rcParams["ytick.labelsize"] = 7
    plt.rcParams["legend.fontsize"] = 7

    print("Figure 16.5 Graur-style mutational-load bound")
    print("G_haploid_bp", "%.4e" % G)
    print("mu_primary_per_bp_per_generation", "%.4e" % MU)
    print("identity_p1 F_min = 2 * exp(2 * G * f * mu)")
    print("published_ceiling_Graur_2017_percent 25  (not a script output)")
    print("published_ceiling_Graur_2019_percent 15  (not a script output)")
    print("constraint_band_percent 8.2 to 10.7")
    print("ENCODE_2012_biochemical_percent 80")
    print("truncation_thresholds_T", T_VALUES, "(illustration parameters, not published human values)")

    print("F_min at key functional fractions, mu=%.1e" % MU)
    for p in P_VALUES:
        for f in F_KEYS:
            u = deleterious_count(f, MU, p)
            fmin = float(f_min_multiplicative(f, MU, p))
            print(
                "  p=%.2f  f=%.3f  U=%.4f  W=exp(-U)=%.6e  F_min=%.6e"
                % (p, f, u, math.exp(-u), fmin)
            )

    print("F_min at p=1 for mu grid")
    for mu in MU_VALUES:
        for f in F_KEYS:
            u = deleterious_count(f, mu, 1.0)
            fmin = float(f_min_multiplicative(f, mu, 1.0))
            print("  mu=%.1e  f=%.3f  U=%.4f  F_min=%.6e" % (mu, f, u, fmin))

    print("multiplicative vs truncation, p=1, mu=%.1e" % MU)
    for f in F_KEYS:
        u = deleterious_count(f, MU, 1.0)
        w_mult = math.exp(-u)
        print(
            "  f=%.3f  U=%.4f  W_mult=%.6e  F_mult=%.6e"
            % (f, u, w_mult, 2.0 / w_mult)
        )
        for threshold in T_VALUES:
            w_t = w_truncation(f, MU, 1.0, threshold)
            f_t = f_min_truncation(f, MU, 1.0, threshold)
            print(
                "    T=%d  W_trunc=%.6e  F_trunc=%.6e" % (threshold, w_t, f_t)
            )

    fig = plt.figure(figsize=(183 * bs.MM, 156 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.58, 0.40, 0.28])
    ax_b = fig.add_axes([0.59, 0.58, 0.38, 0.28])
    ax_c = fig.add_axes([0.09, 0.10, 0.40, 0.28])
    ax_d = fig.add_axes([0.59, 0.10, 0.38, 0.28])

    for p, col, ls, lab in P_CURVES:
        ax_a.plot(
            F_GRID * 100.0,
            f_min_multiplicative(F_GRID, MU, p),
            color=col, lw=1.3, ls=ls, label=lab, zorder=3, clip_on=True,
        )
    mark_constraint_band(ax_a)
    ax_a.set_yscale("log")
    ax_a.set_xlim(0.0, 30.0)
    ax_a.set_ylim(1.5, 2.0e10)
    ax_a.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Functional fraction, f (%)")
    ax_a.set_ylabel("Required mean fertility, F_min")
    ax_a.set_yticks(LOG_YTICKS)
    ax_a.set_yticklabels(LOG_YLABELS)
    ax_a.legend(
        frameon=False, loc="lower left", bbox_to_anchor=(0.00, 1.08),
        ncol=4, fontsize=7, handlelength=1.6, columnspacing=0.9, borderaxespad=0.0,
    )
    # Place labels in whitespace beside the markers, not on the band or curves.
    ax_a.text(7.6, 2.0e5, "8.2-10.7%", color=bs.BLUE, fontsize=7, ha="right", va="center")
    ax_a.text(15.5, 4.0e8, "15% 2019", color=bs.RED, fontsize=7, ha="left", va="center")
    ax_a.text(24.2, 4.0e9, "25% 2017", color=bs.PURPLE, fontsize=7, ha="right", va="center")
    ax_a.text(-0.16, 1.22, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

    for mu, col, ls, lab in MU_CURVES:
        ax_b.plot(
            F_GRID * 100.0,
            f_min_multiplicative(F_GRID, mu, 1.0),
            color=col, lw=1.3, ls=ls, label=lab, zorder=3, clip_on=True,
        )
    mark_constraint_band(ax_b)
    ax_b.set_yscale("log")
    ax_b.set_xlim(0.0, 30.0)
    ax_b.set_ylim(1.5, 2.0e10)
    ax_b.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Functional fraction, f (%)")
    ax_b.set_ylabel("Required mean fertility, F_min")
    ax_b.set_yticks(LOG_YTICKS)
    ax_b.set_yticklabels(LOG_YLABELS)
    ax_b.legend(
        frameon=False, loc="lower left", bbox_to_anchor=(0.00, 1.08),
        ncol=3, fontsize=7, handlelength=1.6, columnspacing=0.9, borderaxespad=0.0,
    )
    ax_b.text(-0.18, 1.22, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    u_grid = deleterious_count(F_GRID, MU, 1.0)
    ax_c.plot(F_GRID * 100.0, np.exp(-u_grid), color=bs.RED, lw=1.4, label="multiplicative, W = exp(-U)", zorder=3)
    for threshold, col, ls, lab in T_CURVES:
        w_vals = [w_truncation(f, MU, 1.0, threshold) for f in F_GRID]
        ax_c.plot(F_GRID * 100.0, w_vals, color=col, lw=1.3, ls=ls, label=lab, zorder=3)
    mark_constraint_band(ax_c)
    ax_c.set_xlim(0.0, 30.0)
    ax_c.set_ylim(0.0, 1.05)
    ax_c.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax_c.minorticks_off()
    ax_c.set_xlabel("Functional fraction, f (%)")
    ax_c.set_ylabel("Mean fitness, W")
    ax_c.legend(
        frameon=False, loc="lower left", bbox_to_anchor=(0.00, 1.02),
        ncol=2, fontsize=7, handlelength=1.8, columnspacing=1.0, borderaxespad=0.0,
    )
    ax_c.text(-0.16, 1.04, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    ax_d.plot(
        F_GRID * 100.0,
        f_min_multiplicative(F_GRID, MU, 1.0),
        color=bs.RED, lw=1.4, label="multiplicative, F_min = 2 exp(U)", zorder=3,
    )
    for threshold, col, ls, lab in T_CURVES:
        f_vals = [f_min_truncation(f, MU, 1.0, threshold) for f in F_GRID]
        ax_d.plot(F_GRID * 100.0, f_vals, color=col, lw=1.3, ls=ls, label=lab, zorder=3)
    mark_constraint_band(ax_d)
    ax_d.set_yscale("log")
    ax_d.set_xlim(0.0, 30.0)
    ax_d.set_ylim(1.5, 2.0e10)
    ax_d.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax_d.minorticks_off()
    ax_d.set_xlabel("Functional fraction, f (%)")
    ax_d.set_ylabel("Required mean fertility, F_min")
    ax_d.set_yticks(LOG_YTICKS)
    ax_d.set_yticklabels(LOG_YLABELS)
    ax_d.legend(
        frameon=False, loc="lower left", bbox_to_anchor=(0.00, 1.02),
        ncol=2, fontsize=7, handlelength=1.8, columnspacing=1.0, borderaxespad=0.0,
    )
    ax_d.text(-0.18, 1.04, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    fig.text(
        0.09, 0.985,
        "Haploid G = 3.1e9 bp; primary mu = 1.2e-8;  F_min = 2 exp(2 G f mu) when p = 1",
        fontsize=7, ha="left", va="top",
    )
    fig.text(
        0.09, 0.015,
        "ENCODE 2012 biochemical 80% lies off these axes. Dotted lines: published Graur ceilings, 15% (2019) and 25% (2017).",
        fontsize=7, ha="left", va="bottom",
    )

    path = os.path.join(out, "fig16_5_graur_load_bound")
    save_checked(fig, path)


if __name__ == "__main__":
    main()
