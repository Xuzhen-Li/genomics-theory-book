"""Figure 30.3: published heritability estimates for human height.

Usage: python -B fig30_3_height_heritability_estimators.py OUTDIR
No random numbers.

Panel (a) plots six published estimates of the share of height variance:
  Twin/family quoted h^2: 0.80
    Yang et al. 2015, Nature Genetics 47:1114-1120, DOI 10.1038/ng.3390
    (frequently quoted family/twin narrow-sense heritability for height).
  WGS GREML-LDMS: 0.68 (SE 0.10)
    Wainschtein et al. 2022, Nature Genetics 54:263-273,
    DOI 10.1038/s41588-021-00997-7; 25,465 unrelated individuals.
  Imputed GREML-LDMS: 0.555 (SE 0.023)
    Yang et al. 2015; 44,126 unrelated individuals, ~17 million variants.
  RDR: 0.554 (SE 0.044)
    Young et al. 2018, Nature Genetics 50:1304-1310,
    DOI 10.1038/s41588-018-0178-9; 54,888 Icelanders.
  Array GREML: 0.45 (SE 0.08)
    Yang et al. 2010, Nature Genetics 42:565-569, DOI 10.1038/ng.608;
    294,831 SNPs in 3,925 unrelated people.
  SNP GREML in the WGS sample: 0.48 (SE 0.02)
    Wainschtein et al. 2022.

Panel (b) states what each estimator includes. Error bars in (a) are
published standard errors where the source reports them.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Published point estimates. SE is None when the source does not report one
# for that plotted value.
ROWS = [
    ("Twin/family\nquoted h²", 0.80, None, bs.PURPLE),
    ("WGS\nGREML-LDMS", 0.68, 0.10, bs.BLUE),
    ("Imputed\nGREML-LDMS", 0.555, 0.023, bs.GREEN),
    ("RDR\nIceland", 0.554, 0.044, bs.ORANGE),
    ("Array GREML\n2010", 0.45, 0.08, bs.RED),
    ("SNP GREML\nin WGS sample", 0.48, 0.02, "#4C6A7A"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig30_3_height_heritability_estimators"

    # Independent arithmetic checks of the plotted values.
    assert abs(0.80 - 80 / 100) < 1e-12
    assert abs(0.68 - 68 / 100) < 1e-12
    assert abs(0.555 - 55.5 / 100) < 1e-12
    assert abs(0.554 - 55.4 / 100) < 1e-12
    assert abs(0.45 - 45 / 100) < 1e-12
    assert abs(0.48 - 48 / 100) < 1e-12
    assert abs((0.80 - 0.45) - 0.35) < 1e-12
    assert abs((0.68 - 0.48) - 0.20) < 1e-12
    assert abs((0.555 - 0.45) - 0.105) < 1e-12

    fig = plt.figure(figsize=(196 * bs.MM, 118 * bs.MM))
    ax_a = fig.add_axes([0.18, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.64, 0.08, 0.34, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    y = list(range(len(ROWS)))[::-1]
    vals = [r[1] for r in ROWS]
    ses = [r[2] for r in ROWS]
    colors = [r[3] for r in ROWS]
    ax_a.barh(y, vals, color=colors, height=0.62, zorder=2)
    for yi, val, se in zip(y, vals, ses):
        if se is not None:
            ax_a.errorbar(
                val, yi, xerr=se, fmt="none", ecolor="#222222",
                elinewidth=0.8, capsize=2.2, capthick=0.8, zorder=3,
            )
            if abs(val - 0.45) < 1e-12:
                label = "0.45 ± 0.08"
            elif val < 0.6:
                label = "%.3f ± %.3f" % (val, se)
            else:
                label = "%.2f ± %.2f" % (val, se)
            x_text = val + se + 0.018
        else:
            label = "%.2f" % val
            x_text = val + 0.018
        ax_a.text(x_text, yi, label, va="center", ha="left", fontsize=7, color="#000000")

    ax_a.set_yticks(y)
    ax_a.set_yticklabels([r[0] for r in ROWS])
    ax_a.set_xlim(0.0, 1.12)
    ax_a.set_ylim(-0.55, 5.55)
    ax_a.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xlabel("Share of height variance")
    ax_a.tick_params(axis="y", pad=3)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    print("Figure 30.3 published height heritability estimates")
    for name, val, se, _ in ROWS:
        if se is None:
            print("  %s %.3f" % (name.replace("\n", " "), val))
        else:
            print("  %s %.3f SE %.3f" % (name.replace("\n", " "), val, se))
    print("  gap quoted twin/family minus array GREML: %.2f" % (0.80 - 0.45))
    print("  gap WGS minus SNP GREML in the same sample: %.2f" % (0.68 - 0.48))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Family and twin h²",
        "Quoted height h² is about 0.80.\nShared environment and\nassortative mating can inflate it.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "SNP and sequence h²",
        "Array SNPs recover about 0.45–0.48.\nImputation raises this to 0.555.\nWGS recovers 0.68.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Within-family RDR",
        "RDR uses Mendelian segregation\nand estimates 0.554 for height,\nbelow the quoted twin value.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )

    ax_a.text(-0.28, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(0.00, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    path = os.path.join(out, "fig30_3_height_heritability_estimators")
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)


if __name__ == "__main__":
    main()
