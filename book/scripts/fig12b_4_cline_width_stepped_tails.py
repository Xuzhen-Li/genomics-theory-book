"""Figure 12b.4: single-locus cline widths and stepped introgression tails.

Usage: python -B fig12b_4_cline_width_stepped_tails.py OUTDIR
Seed 20261126 is fixed; the calculations themselves are deterministic.

Panel (a) draws two equilibrium clines at dispersal sigma = 1 and selection
s = 0.05. The haploid environmental step obeys
    0 = (sigma^2 / 2) p'' + sign(x) s p (1 - p).
Its first integral gives the exact centre slope sqrt(s) / (sigma * sqrt(3)),
so the steady-state width is sqrt(3) sigma / sqrt(s). The profile is built
from that first integral. The underdominant tension zone uses the exact
profile p = (1 + tanh(2 x / w)) / 2 with w = sqrt(8) sigma / sqrt(s)
(Barton 1979). Width is the inverse of the maximum slope.
Panel (b) plots those widths against sigma / sqrt(s) for s = 0.02, 0.05
and 0.10 at sigma = 1, with the lines w = sqrt(3) sigma / sqrt(s)
and w = sqrt(8) sigma / sqrt(s).
Panel (c) is a two-locus stepping-stone recursion: 121 demes, nearest-neighbour
migration m = 0.20 so sigma^2 = m, underdominance s = 0.05 at the selected
locus, and a neutral marker recombining at r = 0.50, 0.02 or 0.005. Profiles
are drawn after 6,000 generations from a sharp contact. An unlinked neutral
marker has no equilibrium width; its cline continues to flatten.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
SIGMA = 1.0
S_REF = 0.05
S_SCAN = (0.02, 0.05, 0.10)


def strip_svg_date(path):
    text = open(path, encoding="utf-8").read()
    while "<dc:date>" in text:
        start = text.index("<dc:date>")
        end = text.index("</dc:date>") + len("</dc:date>")
        text = text[:start] + text[end:]
    if "<image" in text:
        raise SystemExit("SVG is not pure vector: " + path)
    if "<dc:date>" in text:
        raise SystemExit("SVG still contains dc:date: " + path)
    open(path, "w", encoding="utf-8").write(text)


def cline_width(x, p):
    slope = np.gradient(p, x)
    return 1.0 / np.max(np.abs(slope))


def underdominance_profile(x, sigma, s):
    w = np.sqrt(8.0) * sigma / np.sqrt(s)
    p = 0.5 * (1.0 + np.tanh(2.0 * x / w))
    return p, w


def environmental_slope(p):
    """Centre-to-edge slope of the haploid step cline, in units of sqrt(s)/sigma."""
    p = np.asarray(p, dtype=float)
    # First integral of 0.5 p_yy + sign(y) p (1-p) = 0, with y = x sqrt(s)/sigma.
    rad = 2.0 / 3.0 - 2.0 * p ** 2 + 4.0 * p ** 3 / 3.0
    rad = np.maximum(rad, 0.0)
    return np.sqrt(rad)


def solve_environmental_cline(sigma, s, half=70.0, n=14001):
    """Steady haploid environmental cline from the first integral.

    The exact width is sqrt(3) sigma / sqrt(s). The profile is obtained by
    integrating dy = dp / p_y from the centre, then reflecting about p = 1/2.
    """
    scale = sigma / np.sqrt(s)
    p_right = np.linspace(0.5, 1.0 - 1e-8, 20001)
    slope = environmental_slope(p_right)
    # dy/dp = 1 / slope; cumulative integral from the centre.
    dp = np.diff(p_right)
    mid_slope = 0.5 * (slope[:-1] + slope[1:])
    y_right = np.concatenate([[0.0], np.cumsum(dp / mid_slope)])
    y = np.concatenate([-y_right[:0:-1], y_right])
    p = np.concatenate([1.0 - p_right[:0:-1], p_right])
    x = np.linspace(-half, half, n)
    y_query = x / scale
    p_x = np.interp(y_query, y, p, left=0.0, right=1.0)
    return x, p_x


def two_locus_clines(r, s=0.05, m=0.20, n=121, gens=6000):
    """Selected locus under underdominance; neutral marker linked by r.

    Haplotypes are rebuilt from allele frequencies and linkage disequilibrium
    after migration, selection and recombination. Ends start fixed for the
    parental coupling and are free to introgress thereafter, with reflecting
    edges.
    """
    x = np.zeros((n, 4))
    mid = n // 2
    x[:mid, 0] = 1.0
    x[mid:, 3] = 1.0
    x[mid] = 0.25
    for _ in range(gens):
        left = np.vstack([x[:1], x[:-1]])
        right = np.vstack([x[1:], x[-1:]])
        x = (1.0 - m) * x + 0.5 * m * (left + right)
        p_s = x[:, 2] + x[:, 3]
        p_m = x[:, 1] + x[:, 3]
        diseq = x[:, 3] - p_s * p_m
        dp = s * p_s * (1.0 - p_s) * (2.0 * p_s - 1.0)
        p_s2 = np.clip(p_s + dp, 1e-12, 1.0 - 1e-12)
        denom = np.maximum(p_s * (1.0 - p_s), 1e-12)
        p_m2 = np.clip(p_m + dp * (diseq / denom), 1e-12, 1.0 - 1e-12)
        diseq2 = (1.0 - r) * diseq
        d_lo = np.maximum(-p_s2 * p_m2, -(1.0 - p_s2) * (1.0 - p_m2))
        d_hi = np.minimum(p_s2 * (1.0 - p_m2), (1.0 - p_s2) * p_m2)
        diseq2 = np.clip(diseq2, d_lo, d_hi)
        x[:, 3] = p_s2 * p_m2 + diseq2
        x[:, 2] = p_s2 * (1.0 - p_m2) - diseq2
        x[:, 1] = (1.0 - p_s2) * p_m2 - diseq2
        x[:, 0] = (1.0 - p_s2) * (1.0 - p_m2) + diseq2
        x = np.clip(x, 0.0, None)
        x /= x.sum(axis=1, keepdims=True)
    p_s = x[:, 2] + x[:, 3]
    p_m = x[:, 1] + x[:, 3]
    diseq = x[:, 3] - p_s * p_m
    pos = np.arange(n) - mid
    return pos, p_s, p_m, diseq


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig12b_4_cline_width_stepped_tails"
    np.random.default_rng(SEED)

    fig = plt.figure(figsize=(180 * bs.MM, 128 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.36])
    ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.36])
    ax_c = fig.add_axes([0.08, 0.10, 0.88, 0.36])

    x_env, p_env = solve_environmental_cline(SIGMA, S_REF)
    x_u = np.linspace(-40.0, 40.0, 1601)
    p_u, w_u_exact = underdominance_profile(x_u, SIGMA, S_REF)
    w_env = cline_width(x_env, p_env)
    w_u = cline_width(x_u, p_u)
    scale = SIGMA / np.sqrt(S_REF)
    print("Figure 12b.4a sigma=%.3f s=%.3f sigma/sqrt(s)=%.4f" % (SIGMA, S_REF, scale))
    print("  environmental width %.4f  ratio to sigma/sqrt(s) %.4f  sqrt(3)=%.4f" % (
        w_env, w_env / scale, np.sqrt(3.0)))
    print("  underdominance width %.4f  exact sqrt(8)*sigma/sqrt(s) %.4f  ratio %.4f" % (
        w_u, w_u_exact, w_u / scale))

    ax_a.plot(x_env, p_env, color=bs.BLUE, lw=1.5, label="environmental step")
    ax_a.plot(x_u, p_u, color=bs.ORANGE, lw=1.5, ls="--", label="heterozygote disadvantage")
    ax_a.set_xlim(-28, 28)
    ax_a.set_ylim(-0.04, 1.16)
    ax_a.set_xlabel("Distance from centre (units of σ)")
    ax_a.set_ylabel("Allele frequency")
    ax_a.legend(frameon=False, loc="upper left", fontsize=6.5, handlelength=2.2)
    ax_a.text(27.2, 0.08, "σ = 1, s = 0.05", ha="right", va="bottom", fontsize=6.5, color="#333333")

    ratios = []
    env_w = []
    und_w = []
    print("Figure 12b.4b width scan")
    for s in S_SCAN:
        xe, pe = solve_environmental_cline(SIGMA, s)
        xu = np.linspace(-50.0, 50.0, 2001)
        pu, w_exact = underdominance_profile(xu, SIGMA, s)
        we = cline_width(xe, pe)
        wu = cline_width(xu, pu)
        ratio = SIGMA / np.sqrt(s)
        ratios.append(ratio)
        env_w.append(we)
        und_w.append(wu)
        print("  s=%.2f  sigma/sqrt(s)=%.4f  env w=%.4f  under w=%.4f  exact under=%.4f" % (
            s, ratio, we, wu, w_exact))
        ax_b.plot(ratio, we, "o", color=bs.BLUE, ms=4.5, zorder=3)
        ax_b.plot(ratio, wu, "s", color=bs.ORANGE, ms=4.5, zorder=3)

    xx = np.linspace(0.0, 9.2, 50)
    ax_b.plot(xx, np.sqrt(3.0) * xx, color=bs.BLUE, lw=1.1, label="√3 σ / √s")
    ax_b.plot(xx, np.sqrt(8.0) * xx, color=bs.ORANGE, lw=1.1, ls="--", label="√8 σ / √s")
    ax_b.plot(xx, xx, color="#333333", lw=0.8, ls=":", label="σ / √s")
    ax_b.set_xlim(0.0, 9.4)
    ax_b.set_ylim(0.0, 26.5)
    ax_b.set_xlabel("σ / √s")
    ax_b.set_ylabel("Cline width")
    ax_b.legend(frameon=False, loc="upper left", fontsize=6.5, handlelength=2.2)

    print("Figure 12b.4c two-locus stepping stone, m=0.20, s=0.05")
    styles = (
        (0.50, bs.GREEN, "-", "marker, r = 0.50"),
        (0.02, bs.PURPLE, "--", "marker, r = 0.02"),
        (0.005, bs.RED, "-.", "marker, r = 0.005"),
    )
    pos_sel = None
    p_sel = None
    for r, col, ls, lab in styles:
        pos, p_s, p_m, diseq = two_locus_clines(r)
        if pos_sel is None:
            pos_sel, p_sel = pos, p_s
            w_sel = cline_width(pos.astype(float), p_s)
            print("  selected width %.4f demes" % w_sel)
            ax_c.plot(pos, p_s, color=bs.BLUE, lw=1.6, label="selected locus")
        w_m = cline_width(pos.astype(float), p_m)
        print("  r=%.3f  marker width %.4f demes  max D %.4f  tail p at deme -40: %.4f" % (
            r, w_m, float(np.max(diseq)), float(p_m[pos == -40][0])))
        ax_c.plot(pos, p_m, color=col, lw=1.25, ls=ls, label=lab)
    ax_c.set_xlim(-60, 60)
    ax_c.set_ylim(-0.04, 1.18)
    ax_c.set_xlabel("Deme")
    ax_c.set_ylabel("Allele frequency")
    ax_c.legend(frameon=False, loc="upper left", fontsize=6.5, ncol=2, handlelength=2.2)

    ax_a.text(-0.16, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.05, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.07, 1.05, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig12b_4_cline_width_stepped_tails")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())


if __name__ == "__main__":
    main()
