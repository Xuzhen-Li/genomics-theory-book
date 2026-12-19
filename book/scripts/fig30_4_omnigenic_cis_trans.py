"""Figure 30.4: cis and trans shares under the omnigenic model.

Usage: python -B fig30_4_omnigenic_cis_trans.py OUTDIR
No random numbers.

Panel (a) plots the partition used by Liu, Li and Pritchard (2019),
Cell 177:1022-1034.e6, DOI 10.1016/j.cell.2019.04.014:
  Expression heritability of a typical gene: about 30% cis and 70% trans.
  The literature range for the trans share is 60-90%; the paper uses 70%.
  Trait heritability if core genes are not co-regulated: about 30% cis
  to core genes and 70% trans, mainly from peripheral genes.
  Trait heritability if core genes are co-regulated: trans effects can
  account for nearly all of the genetic variance. The paper states a
  range from 70% to nearly 100%, not a single point estimate, so that
  case is annotated rather than drawn as a third stacked bar.

Panel (b) records the reading rules: core genes act directly; peripheral
genes act in trans; co-regulation can amplify weak trans effects.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

CIS = 0.30
TRANS = 0.70
TRANS_LOW = 0.60
TRANS_HIGH = 0.90


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig30_4_omnigenic_cis_trans"

    # Independent arithmetic checks.
    assert abs((CIS + TRANS) - 1.0) < 1e-12
    assert abs((1.0 - TRANS) - CIS) < 1e-12
    assert abs((TRANS_LOW + 0.40) - 1.0) < 1e-12
    assert abs((TRANS_HIGH + 0.10) - 1.0) < 1e-12
    assert TRANS_LOW < TRANS < TRANS_HIGH

    fig = plt.figure(figsize=(196 * bs.MM, 118 * bs.MM))
    ax_a = fig.add_axes([0.28, 0.16, 0.30, 0.68])
    ax_b = fig.add_axes([0.62, 0.08, 0.36, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    labels = [
        "Expression heritability\nof a typical gene",
        "Trait heritability,\ncore genes not co-regulated",
    ]
    y = [1, 0]
    ax_a.barh(y, [CIS, CIS], color=bs.BLUE, height=0.52, label="Cis", zorder=2)
    ax_a.barh(y, [TRANS, TRANS], left=[CIS, CIS], color=bs.ORANGE, height=0.52,
              label="Trans", zorder=2)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels(labels)
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(-0.55, 1.55)
    ax_a.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xlabel("Share of heritability")
    ax_a.tick_params(axis="y", pad=3)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.legend(frameon=False, loc="lower right", fontsize=7, ncol=2,
                bbox_to_anchor=(1.0, 1.02))

    for yi in y:
        ax_a.text(CIS / 2.0, yi, "30%", ha="center", va="center",
                  fontsize=7, color="#000000", fontweight="bold")
        ax_a.text(CIS + TRANS / 2.0, yi, "70%", ha="center", va="center",
                  fontsize=7, color="#000000", fontweight="bold")

    print("Figure 30.4 omnigenic cis and trans shares")
    print("  cis share %.2f" % CIS)
    print("  trans share %.2f" % TRANS)
    print("  literature trans range %.2f-%.2f" % (TRANS_LOW, TRANS_HIGH))
    print("  cis + trans = %.2f" % (CIS + TRANS))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Core genes",
        "Direct effects on the trait.\nCis share about 30% when\nco-regulation is weak.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Peripheral genes",
        "Act in trans on core genes.\nAbout 70% of expression\nheritability is trans.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Co-regulated cores",
        "Co-regulation can push the\ntrans share toward nearly\n100% of trait heritability.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    ax_a.text(-0.62, 1.10, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(0.00, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    path = os.path.join(out, "fig30_4_omnigenic_cis_trans")
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)


if __name__ == "__main__":
    main()
