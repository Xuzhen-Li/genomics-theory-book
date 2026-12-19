"""Figure 26.3: Faster-X substitution and Ne scaling of A, X, Y and mtDNA.

Usage: python -B fig26_3_faster_x_ne_scaling.py OUTDIR
No random numbers.

Panel (a). Relative rate of adaptive substitution R_X/A for new beneficial
mutations versus dominance h.

Standard equal-sex-ratio, equal-mutation-rate result of Charlesworth,
Coyne and Barton 1987, Am. Nat. 130:113-146, DOI 10.1086/284701, their
equation written as the X/A ratio in Meisel and Connallon 2013, Trends
Genet. 29:537-544, DOI 10.1016/j.tig.2013.05.009:
    R_X/A = (1 + 2h) / (4h)
This already assumes Ne,X / Ne,A = 3/4. The exact crossover R = 1 is h = 1/2.

Male-biased mutation. Let alpha = mu_male / mu_female. Miyata et al. 1987
and Ellegren 2007, Proc. R. Soc. B 274:1-10, DOI 10.1098/rspb.2006.3720,
give the neutral X/A mutation ratio
    mu_X / mu_A = [2 (2 + alpha)] / [3 (1 + alpha)]
The unscaled adaptive ratio used here is
    R = (mu_X / mu_A) * (1 + 2h) / (4h)
The plotted curve uses alpha = 4, inside the primate range of about 4-6
reported by Ellegren 2007. Then mu_X / mu_A = 0.80.

Skewed breeding sex ratio. Hartl and Clark 1997 formulas, as restated by
Wilson Sayres 2018, Genome Biol. Evol. 10:1064-1078, DOI 10.1093/gbe/evy039:
    Ne,A = 4 Nm Nf / (Nm + Nf)
    Ne,X = 9 Nm Nf / (4 Nm + 2 Nf)
so
    Ne,X / Ne,A = 9 (Nm + Nf) / [8 (2 Nm + Nf)]
The classic (1+2h)/(4h) result already contains the factor 3/4. Replacing
that factor by the realised Ne,X/Ne,A gives
    R = (Ne,X / Ne,A) * (1 + 2h) / (3h)
because (3/4) * (1+2h)/(3h) = (1+2h)/(4h). Setting R = 1 yields the
Faster-X threshold
    h* = rho / (3 - 2 rho),    rho = Ne,X / Ne,A
The plotted curve uses Nm / Nf = 1/2, a female-biased breeding census.
Then rho = 0.84375 and h* = 0.642857...

Panel (b). Ne of A, X, Y and mtDNA as male reproductive variance Vm rises.
Each sex has census N = 10,000 and mean offspring 2. Wright's sex-specific
effective size with that mean is the exact form
    Ne,m = (4 N - 2) / (Vm + 2)
    Ne,f = (4 N - 2) / (Vf + 2)
Females stay Poisson, Vf = 2. Chromosome Ne values then use the Hartl and
Clark / Wilson Sayres 2018 combinations, with Nm and Nf replaced by the
sex-specific effective numbers:
    Ne,A  = 4 Ne,m Ne,f / (Ne,m + Ne,f)
    Ne,X  = 9 Ne,m Ne,f / (4 Ne,m + 2 Ne,f)
    Ne,Y  = Ne,m / 2
    Ne,mt = Ne,f / 2
Under Poisson variance in both sexes the ratios are
    Ne,A : Ne,X : Ne,Y : Ne,mt = 1 : 3/4 : 1/4 : 1/4
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

N_SEX = 10000.0
VF = 2.0
ALPHA = 4.0
NM_OVER_NF = 0.5
H_PRINT = (0.1, 0.25, 0.5, 0.75, 1.0)
VAR_PRINT = (1.0, 2.0, 4.0, 8.0)


def r_standard(h):
    h = np.asarray(h, dtype=float)
    return (1.0 + 2.0 * h) / (4.0 * h)


def mu_x_over_mu_a(alpha):
    return (2.0 * (2.0 + alpha)) / (3.0 * (1.0 + alpha))


def r_male_biased(h, alpha):
    return mu_x_over_mu_a(alpha) * r_standard(h)


def nex_over_nea(nm_over_nf):
    # Ne,X/Ne,A = 9 (Nm + Nf) / [8 (2 Nm + Nf)]
    r = float(nm_over_nf)
    return 9.0 * (r + 1.0) / (8.0 * (2.0 * r + 1.0))


def r_skewed(h, rho):
    h = np.asarray(h, dtype=float)
    return rho * (1.0 + 2.0 * h) / (3.0 * h)


def h_star_standard():
    return 0.5


def h_star_male_biased(alpha):
    # (mu_X/mu_A) * (1+2h) / (4h) = 1
    mu = mu_x_over_mu_a(alpha)
    return mu / (4.0 - 2.0 * mu)


def h_star_skewed(rho):
    return rho / (3.0 - 2.0 * rho)


def ne_sex(n_census, variance):
    return (4.0 * n_census - 2.0) / (variance + 2.0)


def chromosome_ne(vm, vf=VF, n_census=N_SEX):
    nem = ne_sex(n_census, vm)
    nef = ne_sex(n_census, vf)
    nea = 4.0 * nem * nef / (nem + nef)
    nex = 9.0 * nem * nef / (4.0 * nem + 2.0 * nef)
    ney = nem / 2.0
    nemt = nef / 2.0
    return nea, nex, ney, nemt


def assert_svg(path):
    text = open(path, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "<dc:date>" in text or "dc:date" in text:
        raise SystemExit("SVG still contains dc:date")
    print("svg dc:date absent")


def save_figure(fig, path):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)
    assert_svg(path + ".svg")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig26_3_faster_x_ne_scaling"

    rho = nex_over_nea(NM_OVER_NF)
    mu_ratio = mu_x_over_mu_a(ALPHA)
    assert abs(r_standard(0.5) - 1.0) < 1e-12
    assert abs(nex_over_nea(1.0) - 0.75) < 1e-12
    assert abs(mu_x_over_mu_a(1.0) - 1.0) < 1e-12
    nea0, nex0, ney0, nemt0 = chromosome_ne(VF)
    assert abs(nex0 / nea0 - 0.75) < 1e-4
    assert abs(ney0 / nea0 - 0.25) < 1e-4
    assert abs(nemt0 / nea0 - 0.25) < 1e-4

    h = np.linspace(0.05, 1.0, 476)
    fig = plt.figure(figsize=(190 * bs.MM, 88 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.72])

    curves = (
        ("equal sexes", r_standard(h), bs.BLUE, "-",
         h_star_standard()),
        ("alpha = 4", r_male_biased(h, ALPHA), bs.ORANGE, "--",
         h_star_male_biased(ALPHA)),
        ("Nm/Nf = 1/2", r_skewed(h, rho), bs.GREEN, "-.",
         h_star_skewed(rho)),
    )

    print("Figure 26.3 Faster-X and Ne scaling")
    print("  mu_X/mu_A at alpha=4: %.3f" % mu_ratio)
    print("  Ne,X/Ne,A at Nm/Nf=1/2: %.3f" % rho)
    print("  h* standard: %.3f" % h_star_standard())
    print("  h* male-biased alpha=4: %.3f" % h_star_male_biased(ALPHA))
    print("  h* Nm/Nf=1/2: %.3f" % h_star_skewed(rho))

    for name, y, col, ls, hstar in curves:
        ax_a.plot(h, y, color=col, ls=ls, lw=1.45, label=name)
        print("  curve %s" % name)
        for hv in H_PRINT:
            if name.startswith("equal"):
                rv = float(r_standard(hv))
            elif name.startswith("alpha"):
                rv = float(r_male_biased(hv, ALPHA))
            else:
                rv = float(r_skewed(hv, rho))
            print("    h=%.2f  R_X/A=%.3f" % (hv, rv))
        print("    crosses R=1 at h=%.3f" % hstar)

    ax_a.axhline(1.0, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_a.axvline(0.5, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_a.set_xlim(0.05, 1.0)
    ax_a.set_ylim(0.55, 6.4)
    ax_a.set_xticks([0.1, 0.25, 0.5, 0.75, 1.0])
    ax_a.set_xlabel("Dominance of beneficial mutations, h")
    ax_a.set_ylabel("Adaptive substitution ratio R_X/A")
    # Keep the legend entirely to the right of the h = 1/2 guide.
    ax_a.legend(
        loc="upper right", bbox_to_anchor=(0.99, 0.99), frameon=True,
        fancybox=False, framealpha=1.0, edgecolor="none", facecolor="white",
        fontsize=7, handlelength=1.8, borderpad=0.3,
    )
    ax_a.text(0.47, 1.55, "h = 1/2", fontsize=7, color="#333333", ha="right", va="bottom")
    ax_a.text(0.07, 1.18, "R = 1", fontsize=7, color="#333333", ha="left", va="bottom")

    ratios = np.linspace(1.0, 8.0, 281)
    series = {"A": [], "X": [], "Y": [], "mt": []}
    for vr in ratios:
        nea, nex, ney, nemt = chromosome_ne(vr * VF)
        series["A"].append(1.0)
        series["X"].append(nex / nea)
        series["Y"].append(ney / nea)
        series["mt"].append(nemt / nea)
    styles = (
        ("A", bs.BLUE, "-", "autosomes"),
        ("X", bs.ORANGE, "--", "X"),
        ("Y", bs.RED, "-.", "Y"),
        ("mt", bs.GREEN, ":", "mtDNA"),
    )
    print("  Ne ratios versus Ne,A; N_each_sex=10000, Vf=2")
    for key, col, ls, lab in styles:
        ax_b.plot(ratios, series[key], color=col, ls=ls, lw=1.45, label=lab)
    for vr in VAR_PRINT:
        nea, nex, ney, nemt = chromosome_ne(vr * VF)
        print(
            "    Vm/Vf=%.0f  NeA=%.4f  NeX=%.4f  NeY=%.4f  Nemt=%.4f"
            % (vr, nea, nex, ney, nemt)
        )
        print(
            "    Vm/Vf=%.0f  X/A=%.3f  Y/A=%.3f  mt/A=%.3f"
            % (vr, nex / nea, ney / nea, nemt / nea)
        )

    ax_b.set_xlim(1.0, 8.0)
    ax_b.set_ylim(0.10, 1.42)
    ax_b.set_xticks([1, 2, 4, 8])
    ax_b.set_xlabel("Male / female reproductive variance, Vm/Vf")
    ax_b.set_ylabel("Ne relative to autosomal Ne")
    # Headroom above the autosomal line keeps the legend off every curve.
    ax_b.legend(loc="upper left", bbox_to_anchor=(0.02, 0.98), frameon=False,
                fontsize=7, handlelength=2.4, ncol=2)

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.16, 1.04, lab, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom")

    path = os.path.join(out, "fig26_3_faster_x_ne_scaling")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
