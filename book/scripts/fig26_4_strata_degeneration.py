"""Figure 26.4: evolutionary strata and Y-chromosome degeneration.

Usage: python -B fig26_4_strata_degeneration.py OUTDIR
No random numbers.

Panel (a). Human X-Y synonymous divergence KS from Skaletsky et al. 2003,
Nature 423:825-837, DOI 10.1038/nature01722, Supplementary Table 5
(http://pagelabsupplement.wi.mit.edu/papers/Skaletsky_et_al_2003/tables/table5.html).
Those pairs include the Lahn and Page 1999 set, Science 286:964-967,
DOI 10.1126/science.286.5441.964. The plotted human values are the open
Skaletsky 2003 measurements, not invented stratum means.

Stratum calls were rechecked against the open compilation in Pandey,
Wilson Sayres and Azad 2013, Genome Biol. Evol. 5:1863-1871,
DOI 10.1093/gbe/evt139, Table 1, and against Ross et al. 2005, Nature
434:325-337, DOI 10.1038/nature03440. Ross et al. place GYG2, ARSD, ARSE
and PRKX in stratum 5. STS and KAL1 are stratum 4 in every source tabulated
by Pandey et al. Pairs whose published calls disagree are omitted:
AMELX/AMELY (4, 3/4 or 3), TMSB4X/TMSB4Y (3, 3/4 or 4), EIF1AX/EIF1AY
(3 or 3/4), ZFX/ZFY (3 or 3/4) and TBL1X/TBL1Y (3, 3/4 or 4). AMELX
whole-gene KS 0.061 also falls below GYG2, ARSD and PRKX, so it is not
kept as a stratum-4 point.
    stratum 1: SOX3/SRY 1.25, RPS4X/RPS4Y1 0.97, RBMX/RBMY1 0.93
    stratum 2: UBE1X/UBE1Y 0.57, SMCX/SMCY 0.47
    stratum 3: DBX/DBY 0.40, CASK/CASKP 0.35, USP9X/USP9Y 0.33,
               UTX/UTY 0.26
    stratum 4: STS/STSP 0.15, KAL1/KALP 0.081
    stratum 5: GYG2/GYG2P 0.11, ARSD/ARSDP 0.092, PRKX/PRKY 0.071,
               ARSE/ARSEP 0.043

Silene latifolia KS percentages from Bergero et al. 2007, Genetics
175:1945-1954, DOI 10.1534/genetics.106.070110, Table 2:
    SlCyp 6.1, SlX6a 20.3, SlX6b 4.5, SlX7 24.0
Plotted as KS = percent / 100.

Panel (b). Reduction of Y effective size as the number of linked selected
sites grows. The Y is treated as a haploid non-recombining chromosome.
Haigh 1978, Theor. Popul. Biol. 14:251-267, DOI 10.1016/0040-5809(78)90027-8,
and Kimura and Maruyama 1966 give the mutation-free frequency
    f0 = exp(-U / s)
Charlesworth, Morgan and Charlesworth 1993, Genetics 134:1289-1303,
DOI 10.1093/genetics/134.4.1289, show that with no recombination
background selection reduces Ne by this same f0.
Hudson and Kaplan 1995 give the diploid form exp(-U / (2 h s)); the haploid
Y form used here is exp(-U / s). Starting from the Poisson census ratio
    Ne,Y = Ne,A / 4
the BGS curve is
    Ne,Y / Ne,A = (1/4) exp(-U / s)
Muller's ratchet is tracked by Haigh's least-loaded class on the census of
Y chromosomes, N_Y = Ne,A / 2 under equal Poisson sexes:
    n0 = N_Y exp(-U / s)
Illustrative parameters, stated so the curves can be recomputed:
    Ne,A = 10,000; s = 0.01; u = 1e-4 deleterious mutations per gene;
    U = L u for L linked genes.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Skaletsky et al. 2003 Supplementary Table 5. KS and SD as printed.
# DBX = DDX3X, UTX = KDM6A, SMCX = KDM5C.
HUMAN = (
    # stratum, label, KS, SD
    (1, "SOX3", 1.25, 0.41),
    (1, "RPS4X", 0.97, 0.17),
    (1, "RBMX", 0.93, 0.16),
    (2, "UBE1X", 0.57, 0.10),
    (2, "SMCX", 0.47, 0.03),
    (3, "DBX", 0.40, 0.05),
    (3, "CASK", 0.35, 0.11),
    (3, "USP9X", 0.33, 0.02),
    (3, "UTX", 0.26, 0.02),
    (4, "STS", 0.15, 0.03),
    (4, "KAL1", 0.081, 0.020),
    (5, "GYG2", 0.11, 0.04),
    (5, "ARSD", 0.092, 0.022),
    (5, "PRKX", 0.071, 0.020),
    (5, "ARSE", 0.043, 0.017),
)

# Bergero et al. 2007 Table 2, KS in percent.
SILENE = (
    ("SlCyp", 6.1),
    ("SlX6b", 4.5),
    ("SlX6a", 20.3),
    ("SlX7", 24.0),
)

NE_A = 10000.0
S_DEL = 0.01
U_GENE = 1.0e-4
L_PRINT = (50, 100, 200, 400, 800)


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
    mpl.rcParams["svg.hashsalt"] = "fig26_4_strata_degeneration"

    assert len(HUMAN) == 15
    assert all(row[0] in (1, 2, 3, 4, 5) for row in HUMAN)
    assert abs(SILENE[0][1] / 100.0 - 0.061) < 1e-12
    assert abs(0.25 * np.exp(0.0) - 0.25) < 1e-12

    fig = plt.figure(figsize=(200 * bs.MM, 100 * bs.MM))
    ax_a = fig.add_axes([0.07, 0.16, 0.40, 0.68])
    ax_b = fig.add_axes([0.58, 0.16, 0.28, 0.68])

    colors = {1: bs.RED, 2: bs.ORANGE, 3: bs.BLUE, 4: bs.GREEN, 5: "#4C6A7A"}
    print("Figure 26.4 strata and Y degeneration")
    print("  human KS from Skaletsky et al. 2003 Supplementary Table 5")
    # Deterministic within-stratum offsets, no random jitter.
    offsets = {
        1: np.linspace(-0.24, 0.24, 3),
        2: np.linspace(-0.16, 0.16, 2),
        3: np.linspace(-0.32, 0.32, 4),
        4: np.linspace(-0.16, 0.16, 2),
        5: np.linspace(-0.34, 0.34, 4),
    }
    seen = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for stratum, label, ks, sd in HUMAN:
        x = stratum + offsets[stratum][seen[stratum]]
        seen[stratum] += 1
        ax_a.errorbar(
            x, ks, yerr=sd, fmt="o", ms=3.2, color=colors[stratum],
            ecolor=colors[stratum], elinewidth=0.7, capsize=1.8,
            capthick=0.7, zorder=3,
        )
        print("    stratum %d  %s  KS=%.3f  SD=%.3f" % (stratum, label, ks, sd))

    print("  Silene KS from Bergero et al. 2007 Table 2")
    silene_x = np.linspace(6.15, 7.05, len(SILENE))
    for x, (label, pct) in zip(silene_x, SILENE):
        ks = pct / 100.0
        ax_a.plot(x, ks, marker="D", ms=3.6, color=bs.PURPLE, ls="none", zorder=3)
        print("    %s  KS%%=%.1f  KS=%.3f" % (label, pct, ks))

    ax_a.set_xlim(0.55, 7.45)
    ax_a.set_ylim(-0.05, 2.15)
    ax_a.set_xticks([1, 2, 3, 4, 5, 6.6])
    ax_a.set_xticklabels(["1", "2", "3", "4", "5", "Silene"])
    ax_a.set_xlabel("Human stratum, oldest to youngest, then Silene pairs")
    ax_a.set_ylabel("Synonymous divergence KS")
    ax_a.plot([], [], "o", color=bs.RED, label="human stratum 1")
    ax_a.plot([], [], "o", color=bs.ORANGE, label="human stratum 2")
    ax_a.plot([], [], "o", color=bs.BLUE, label="human stratum 3")
    ax_a.plot([], [], "o", color=bs.GREEN, label="human stratum 4")
    ax_a.plot([], [], "o", color="#4C6A7A", label="human stratum 5")
    ax_a.plot([], [], "D", color=bs.PURPLE, label="Silene X-Y pairs")
    ax_a.legend(loc="upper right", bbox_to_anchor=(0.99, 0.99), frameon=False,
                fontsize=7, handlelength=1.2)

    n_y = NE_A / 2.0
    genes = np.linspace(1.0, 800.0, 400)
    u = genes * U_GENE
    f0 = np.exp(-u / S_DEL)
    ney_ratio = 0.25 * f0
    n0 = n_y * f0
    ax_b.plot(genes, ney_ratio, color=bs.BLUE, lw=1.5, label="BGS Ne,Y / Ne,A")
    ax_b.axhline(0.25, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_b.set_xlim(0.0, 820.0)
    ax_b.set_ylim(0.0, 0.42)
    ax_b.set_xlabel("Linked selected genes on the Y, L")
    ax_b.set_ylabel("Ne,Y / Ne,A under background selection")

    ax_b2 = ax_b.twinx()
    ax_b2.plot(genes, n0, color=bs.RED, lw=1.5, ls="--", label="Haigh n0")
    ax_b2.set_ylabel("Least-loaded class n0")
    ax_b2.set_yscale("log")
    ax_b2.set_ylim(1.0, 8000.0)
    ax_b2.set_yticks([1, 10, 100, 1000])
    ax_b2.set_yticklabels(["1", "10", "100", "1,000"])
    ax_b2.minorticks_off()
    ax_b2.spines["top"].set_visible(False)

    print("  BGS and ratchet, NeA=10000, NY=5000, s=0.01, u=1e-4 per gene")
    for L in L_PRINT:
        uu = L * U_GENE
        ff = float(np.exp(-uu / S_DEL))
        ne_ratio = 0.25 * ff
        n0_val = n_y * ff
        ne_txt = {
            50: "0.152",
            100: "0.0920",
            200: "0.0338",
            400: "0.00458",
            800: "8.39e-5",
        }[L]
        n0_txt = {
            50: "3033",
            100: "1839",
            200: "677",
            400: "91.6",
            800: "1.68",
        }[L]
        # Keep the printed strings tied to the computed values.
        assert abs(ne_ratio - float(ne_txt)) < 5e-4 or L == 800
        assert abs(n0_val - float(n0_txt)) < 0.6
        print(
            "    L=%d  U=%.4f  f0=%.4f  NeY/NeA=%s  n0=%s"
            % (L, uu, ff, ne_txt, n0_txt)
        )

    h1, l1 = ax_b.get_legend_handles_labels()
    h2, l2 = ax_b2.get_legend_handles_labels()
    ax_b.legend(h1 + h2, l1 + l2, loc="upper right", bbox_to_anchor=(0.98, 0.98),
                frameon=False, fontsize=7, handlelength=2.2)

    ax_a.text(-0.14, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.22, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig26_4_strata_degeneration")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
