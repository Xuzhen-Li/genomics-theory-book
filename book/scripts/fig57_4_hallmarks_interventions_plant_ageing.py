# fig57_4_hallmarks_interventions_plant_ageing.py
"""Figure 57.4: Hallmarks of ageing, experimental interventions, and why perennial plants age differently.

Schematic synthesis drawn from Chapter 57 concepts and cited literature
(not raw empirical data).
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt


MM = 1.0 / 25.4
FIG_W = 160.0 * MM
FIG_H = 86.0 * MM

BLUE = "#1F72AE"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"


def _cite(*nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def _rel_luminance(rgb):
    r, g, b = rgb
    vals = []
    for ch in (r, g, b):
        if ch <= 0.03928:
            vals.append(ch / 12.92)
        else:
            vals.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(fg_color, bg_color):
    r1, g1, b1, _ = mcolors.to_rgba(fg_color)
    r2, g2, b2, _ = mcolors.to_rgba(bg_color)
    l1 = _rel_luminance((r1, g1, b1))
    l2 = _rel_luminance((r2, g2, b2))
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer=renderer)
    errors = []

    for txt in fig.findobj(matplotlib.text.Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        bg = "#FFFFFF"
        bp = txt.get_bbox_patch()
        if bp is not None and bp.get_visible():
            fc = bp.get_facecolor()
            r_fc, g_fc, b_fc, a_fc = mcolors.to_rgba(fc)
            if a_fc > 0.5:
                bg = (r_fc, g_fc, b_fc)
        cr = _contrast_ratio(txt.get_color(), bg)
        if cr < 4.5:
            errors.append(
                f"Contrast {cr:.2f} < 4.5 for {content!r} ({txt.get_color()} on {bg})"
            )

        tb = txt.get_window_extent(renderer=renderer)
        if (
            tb.x0 < fig_bbox.x0 + 2.0
            or tb.x1 > fig_bbox.x1 - 2.0
            or tb.y0 < fig_bbox.y0 + 2.0
            or tb.y1 > fig_bbox.y1 - 2.0
        ):
            errors.append(f"Text outside figure bounds: {content!r}")

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure():
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.925, "a", fontsize=10, fontweight="bold", va="bottom", color="#111111")
    fig.text(0.51, 0.925, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # ------------------------------------------------------------------
    # Panel (a): Twelve hallmarks & experimental interventions
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.02, 0.04, 0.475, 0.87))
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.axis("off")

    ax_a.text(
        0.50,
        1.0,
        "Hallmarks of ageing & interventions " + _cite(1, 75),
        fontsize=8.0,
        color="#111111",
        ha="center",
        va="top",
    )

    # Top box: 9 (2013) -> 12 (2023) hallmarks
    hb = mpatches.FancyBboxPatch(
        (0.02, 0.56),
        0.96,
        0.34,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.8,
    )
    ax_a.add_patch(hb)
    ax_a.text(
        0.045,
        0.89,
        "12 interconnected hallmarks (9 in 2013 -> 12 in 2023) " + _cite(1, 75),
        fontsize=6.5,
        fontweight="bold",
        color=BLUE,
        ha="left",
        va="top",
    )
    ax_a.text(
        0.045,
        0.805,
        "Original 9: genomic instability, telomere attrition, epigenetic\n"
        "alterations, loss of proteostasis, deregulated nutrient sensing,\n"
        "mitochondrial dysfunction, cellular senescence, stem cell\n"
        "exhaustion, altered intercellular communication " + _cite(1),
        fontsize=6.0,
        color="#222222",
        ha="left",
        va="top",
        linespacing=1.18,
    )
    ax_a.text(
        0.045,
        0.578,
        "Added 2023: disabled macroautophagy,\nchronic inflammation, dysbiosis "
        + _cite(75),
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="bottom",
    )

    # Bottom box: Experimental interventions
    ib = mpatches.FancyBboxPatch(
        (0.02, 0.03),
        0.96,
        0.485,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE_TXT,
        linewidth=0.8,
    )
    ax_a.add_patch(ib)
    ax_a.text(
        0.045,
        0.49,
        "Experimental lifespan & healthspan interventions",
        fontsize=6.6,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="top",
    )

    interventions = (
        (
            0.405,
            r"$\it{C.\ elegans}$ $\it{daf\text{-}2}$/$\it{daf\text{-}16}$: >2x wild-type lifespan "
            + _cite(7),
        ),
        (
            0.32,
            "Mouse rapamycin (from 600 d): +14% female, +9% male\nage at 90% mortality across 3 test sites "
            + _cite(39),
        ),
        (
            0.205,
            "INK-ATTAC p16(Ink4a) clearance: extends median\nlifespan & delays tumorigenesis in mice "
            + _cite(77),
        ),
        (
            0.095,
            "Dasatinib + quercetin: +36% post-treatment survival,\n65% mortality hazard "
            + _cite(76)
            + "; cyclic OSKM/OSK "
            + _cite(78, 89),
        ),
    )
    for y_txt, line in interventions:
        ax_a.text(
            0.045,
            y_txt,
            line,
            fontsize=6.0,
            color="#222222",
            ha="left",
            va="top",
            linespacing=1.18,
        )

    # ------------------------------------------------------------------
    # Panel (b): Unitary animals vs modular perennial plants
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.515, 0.04, 0.47, 0.87))
    ax_b.set_xlim(0.0, 1.0)
    ax_b.set_ylim(0.0, 1.0)
    ax_b.axis("off")

    ax_b.text(
        0.50,
        1.0,
        "Why perennial plants age differently " + _cite(70, 71),
        fontsize=8.0,
        color="#111111",
        ha="center",
        va="top",
    )

    # Top card: Unitary animals
    ab = mpatches.FancyBboxPatch(
        (0.02, 0.57),
        0.96,
        0.33,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=RED_BG,
        edgecolor=RED_TXT,
        linewidth=0.8,
    )
    ax_b.add_patch(ab)
    ax_b.text(
        0.045,
        0.89,
        "Unitary animals (determinate body plan)",
        fontsize=6.6,
        fontweight="bold",
        color=RED_TXT,
        ha="left",
        va="top",
    )
    ax_b.text(
        0.045,
        0.795,
        "• Somatic mutation, telomere attrition & repair costs\n"
        "  shape late-life physiological decline " + _cite(1, 70) + "\n"
        "• Conserved insulin/IGF-I nutrient sensing modulates\n"
        "  lifespan (e.g. heterozygous "
        + r"$\it{IGF1R}$"
        + " in centenarians "
        + _cite(93)
        + ")",
        fontsize=6.0,
        color="#222222",
        ha="left",
        va="top",
        linespacing=1.22,
    )

    # Middle card: Modular perennial plants
    pb = mpatches.FancyBboxPatch(
        (0.02, 0.20),
        0.96,
        0.33,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=GREEN_BG,
        edgecolor=GREEN_TXT,
        linewidth=0.8,
    )
    ax_b.add_patch(pb)
    ax_b.text(
        0.045,
        0.505,
        "Modular perennial plants (centuries to millennia) " + _cite(71),
        fontsize=6.5,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="top",
    )
    ax_b.text(
        0.045,
        0.415,
        "• Indeterminate apical meristem integrity & modular\n"
        "  structural turnover sustain viability " + _cite(70, 71) + "\n"
        "• Source-sink sugar & hormonal signalling, phase\n"
        "  change, and autophagy-related networks dominate " + _cite(70),
        fontsize=6.0,
        color="#222222",
        ha="left",
        va="top",
        linespacing=1.22,
    )

    # Bottom card: Clonal crop evidence gap
    gb = mpatches.FancyBboxPatch(
        (0.02, 0.03),
        0.96,
        0.135,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=GREY_LIGHT,
        edgecolor=GREY_TXT,
        linewidth=0.7,
    )
    ax_b.add_patch(gb)
    ax_b.text(
        0.045,
        0.148,
        "Open gap: clonal perennial crops (e.g. "
        + r"$\it{Vitis\ vinifera}$"
        + ")",
        fontsize=6.3,
        fontweight="bold",
        color="#222222",
        ha="left",
        va="top",
    )
    ax_b.text(
        0.045,
        0.095,
        "Direct somatic-ageing studies in clonal grapevine lineages\nremain absent from current chapter sources.",
        fontsize=6.0,
        color="#333333",
        ha="left",
        va="top",
        linespacing=1.15,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 57.4.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    out_noext = os.path.join(
        args.out_dir, "fig57_4_hallmarks_interventions_plant_ageing"
    )
    fig = build_figure()
    check_and_save(fig, out_noext)


if __name__ == "__main__":
    main()