"""Figure 19.6: Walsh 1995 probability that a new function fixes before a null.

Usage: python -B fig19_6_walsh_neo_versus_pseudo.py OUTDIR
No random numbers.

Walsh 1995, Genetics 139:421-428, DOI 10.1093/genetics/139.1.421, states
that if advantageous mutations are additive with selection coefficient s
and the ratio of advantageous to null mutations is rho, the probability
that an advantageous allele is fixed first is
    P = ([1 - exp(-S)] / [rho S] + 1)^(-1),
where S = 4 Ne s. Null alleles are treated as neutral. The paper states
that the probability of a pseudogene is high unless rho S >> 1.

Panel (a). P versus Ne for s = 0.01 and four values of rho.
Panel (b). The same curves against the product rho S.
Panel (c). P at selected Ne values, printed for the chapter.
Panel (d). The complementary probability of a pseudogene, 1 - P.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

S_COEF = 0.01
RHOS = (1e-4, 1e-3, 1e-2, 1e-1)
RHO_COLORS = (bs.BLUE, bs.ORANGE, bs.GREEN, bs.RED)
RHO_STYLES = ("-", "--", "-.", ":")
RHO_MARKERS = ("o", "s", "^", "D")
NE_PRINT = (1e3, 1e4, 1e5, 1e6)
NE_GRID = np.logspace(2.0, 7.0, 401)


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


def p_neo(ne, rho, s=S_COEF):
    ne = np.asarray(ne, dtype=float)
    scaled = 4.0 * ne * s
    # Walsh 1995: P = ([1 - exp(-S)] / [rho S] + 1)^(-1), S = 4 Ne s.
    return 1.0 / ((1.0 - np.exp(-scaled)) / (rho * scaled) + 1.0)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig19_6_walsh_neo_versus_pseudo"

    fig = plt.figure(figsize=(196 * bs.MM, 148 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.34])
    ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.34])
    ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.34])
    ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.34])

    print("Figure 19.6 Walsh 1995 neo-versus-pseudo probabilities")
    print("  s = %.2f" % S_COEF)
    for rho, col, ls, mk in zip(RHOS, RHO_COLORS, RHO_STYLES, RHO_MARKERS):
        p = p_neo(NE_GRID, rho)
        ax_a.plot(NE_GRID, p, color=col, lw=1.4, ls=ls, label=r"$\rho = %.0e$" % rho)
        rho_s = rho * 4.0 * NE_GRID * S_COEF
        mark_idx = np.linspace(20, len(NE_GRID) - 21, 8, dtype=int)
        ax_b.plot(
            rho_s, p, color=col, lw=1.4, ls=ls, marker=mk, markevery=mark_idx,
            ms=3.6, label=r"$\rho = %.0e$" % rho,
        )
        for ne in NE_PRINT:
            pv = float(p_neo(ne, rho))
            print("  rho=%.0e Ne=%.0e P_neo=%.4f P_pseudo=%.4f rhoS=%.4f" % (
                rho, ne, pv, 1.0 - pv, rho * 4.0 * ne * S_COEF
            ))

    ax_a.set_xscale("log")
    ax_a.set_xlim(7e1, 1.4e7)
    ax_a.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6, 1e7])
    ax_a.minorticks_off()
    ax_a.set_ylim(-0.03, 1.18)
    ax_a.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax_a.set_xlabel(r"Effective population size, $N_e$")
    ax_a.set_ylabel("Probability new function fixes first")
    ax_a.legend(frameon=False, loc="lower right", fontsize=7)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.text(-0.18, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

    ax_b.axvline(1.0, color="#333333", lw=0.8, ls="--", zorder=1)
    ax_b.set_xscale("log")
    ax_b.set_xlim(2e-4, 7e3)
    ax_b.set_xticks([1e-3, 1e-1, 1e1, 1e3])
    ax_b.minorticks_off()
    ax_b.set_ylim(-0.03, 1.18)
    ax_b.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax_b.set_xlabel(r"Scaled product, $\rho S$")
    ax_b.set_ylabel("Probability new function fixes first")
    ax_b.legend(frameon=False, loc="lower right", fontsize=7)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.text(1.15, 0.08, r"$\rho S = 1$", ha="left", va="bottom", fontsize=7)
    ax_b.text(-0.20, 1.06, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    width = 0.18
    x = np.arange(len(NE_PRINT))
    for i, (rho, col) in enumerate(zip(RHOS, RHO_COLORS)):
        vals = [float(p_neo(ne, rho)) for ne in NE_PRINT]
        ax_c.bar(x + (i - 1.5) * width, vals, width=width, color=col, label=r"$\rho = %.0e$" % rho, zorder=2)
    ax_c.set_xticks(x)
    ax_c.set_xticklabels([r"$10^{3}$", r"$10^{4}$", r"$10^{5}$", r"$10^{6}$"])
    ax_c.set_ylim(0, 1.28)
    ax_c.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax_c.set_xlabel(r"Effective population size, $N_e$")
    ax_c.set_ylabel("Probability new function fixes first")
    ax_c.legend(frameon=False, loc="upper left", fontsize=7, ncol=2)
    ax_c.spines["top"].set_visible(False)
    ax_c.spines["right"].set_visible(False)
    ax_c.text(-0.18, 1.06, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    for rho, col, ls in zip(RHOS, RHO_COLORS, RHO_STYLES):
        ax_d.plot(NE_GRID, 1.0 - p_neo(NE_GRID, rho), color=col, lw=1.4, ls=ls, label=r"$\rho = %.0e$" % rho)
    ax_d.set_xscale("log")
    ax_d.set_xlim(7e1, 1.4e7)
    ax_d.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6, 1e7])
    ax_d.minorticks_off()
    ax_d.set_ylim(-0.03, 1.18)
    ax_d.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax_d.set_xlabel(r"Effective population size, $N_e$")
    ax_d.set_ylabel("Probability a pseudogene fixes first")
    ax_d.legend(frameon=False, loc="upper right", fontsize=7)
    ax_d.spines["top"].set_visible(False)
    ax_d.spines["right"].set_visible(False)
    ax_d.text(-0.20, 1.06, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig19_6_walsh_neo_versus_pseudo")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())
    print("bookstyle.check", bs.check(fig))


if __name__ == "__main__":
    main()
