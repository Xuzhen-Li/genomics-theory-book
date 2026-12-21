"""Figure 62.3: Genome reduction and genes of unknown function in a minimal bacterial cell.

Schematic summary drawn for this book from chapter concepts and cited literature
(refs 5, 14, 53, 55); not raw empirical sequence data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyBboxPatch


MM = 1.0 / 25.4
BLUE = "#1F72AE"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#555555"
GREY_BAND = "#BFBFBF"
GREY_DARK = "#222222"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(hex_or_rgb):
    r, g, b = to_rgb(hex_or_rgb)
    vals = []
    for c in (r, g, b):
        if c <= 0.03928:
            vals.append(c / 12.92)
        else:
            vals.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(fg)
    l2 = _rel_lum(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    for txt in fig.findobj(match=matplotlib.text.Text):
        if not txt.get_visible():
            continue
        s = txt.get_text().strip()
        if not s:
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            raise ValueError(f"Font size {fs:.2f} < 6.0 for text: {s!r}")

        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            if fc is not None:
                r, g, b, a = fc
                if a > 0.5:
                    bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            raise ValueError(f"Low contrast {cr:.2f} for text {s!r} ({fg} on {bg})")

        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            raise ValueError(
                f"Text out of figure bounds ({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}) "
                f"in ({fig_w:.1f},{fig_h:.1f}): {s!r}"
            )

    fig.savefig(path_noext + ".png", dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(path_noext + ".svg", bbox_inches="tight", pad_inches=0.15)


def build_figure():
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
            "axes.linewidth": 0.5,
            "axes.grid": False,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 86 * MM), facecolor="white")

    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)
    fig.text(0.505, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)

    # Panel (a): Genome size reduction (JCVI-syn1.0 -> JCVI-syn3.0) & unknown genes
    ax_a = fig.add_axes((0.085, 0.22, 0.375, 0.62))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    x_pos = (0.0, 1.0)
    sizes_kb = (1079.0, 531.0)
    bar_colors = (GREY_BAND, BLUE)

    ax_a.bar(x_pos, sizes_kb, width=0.52, color=bar_colors, edgecolor=GREY_DARK, linewidth=0.6, zorder=2)

    # Value labels above bars
    ax_a.text(0.0, 1110.0, "1,079 kb", ha="center", va="bottom", fontsize=6.8, fontweight="bold", color=GREY_DARK)
    ax_a.text(1.0, 562.0, "531 kb\n(473 genes)", ha="center", va="bottom", fontsize=6.6, fontweight="bold", color=BLUE, linespacing=1.2)

    # Highlight 149 unknown-function genes inside JCVI-syn3.0 bar proportionally
    unk_frac = 149.0 / 473.0
    unk_h = 531.0 * unk_frac
    ax_a.bar((1.0,), (unk_h,), width=0.52, color=ORANGE, edgecolor=GREY_DARK, linewidth=0.6, zorder=3)
    ax_a.text(
        1.0,
        unk_h + 25.0,
        "324\nknown",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=GREY_DARK,
        bbox=dict(boxstyle="round,pad=0.14", facecolor=BLUE_BG, edgecolor="none"),
        zorder=4,
    )
    ax_a.text(
        1.0,
        unk_h * 0.5,
        "149\nunknown",
        ha="center",
        va="center",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        bbox=dict(boxstyle="round,pad=0.14", facecolor=ORANGE_BG, edgecolor="none"),
        zorder=4,
    )

    ax_a.set_xlim(-0.55, 1.55)
    ax_a.set_ylim(0.0, 1280.0)
    ax_a.set_xticks(x_pos)
    ax_a.set_xticklabels(
        (f"JCVI-syn1.0\n{_cite(5, 14)}", f"JCVI-syn3.0\n{_cite(5)}"),
        fontsize=6.8,
        color=GREY_DARK,
    )
    ax_a.set_yticks((0, 300, 600, 900, 1200))
    ax_a.set_ylabel("Genome size (kb)", fontsize=7.5, color=GREY_DARK)
    ax_a.tick_params(labelsize=6.8, colors=GREY_DARK)

    ax_a.set_title(
        f"$\\it{{M.\\ mycoides}}$ genome reduction {_cite(5, 14)}",
        fontsize=7.8,
        fontweight="bold",
        color=GREY_DARK,
        pad=10,
    )

    # Panel (b): JCVI-syn3A (543 kbp, 493 genes) breakdown schematic
    ax_b = fig.add_axes((0.515, 0.05, 0.465, 0.86))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    ax_b.text(
        5.0,
        9.65,
        f"JCVI-syn3A derivative (543 kbp, 493 genes) {_cite(53, 55)}",
        ha="center",
        va="top",
        fontsize=7.8,
        fontweight="bold",
        color=GREY_DARK,
    )

    # Top header card: +19 genes restored
    top_box = FancyBboxPatch(
        (0.3, 7.25),
        9.4,
        1.70,
        boxstyle="round,pad=0.14,rounding_size=0.25",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.9,
        zorder=2,
    )
    ax_b.add_patch(top_box)
    ax_b.text(
        0.65,
        8.68,
        f"Restored 19 genes → normal morphology {_cite(53, 55)}",
        ha="left",
        va="top",
        fontsize=6.8,
        fontweight="bold",
        color=BLUE,
    )
    ax_b.text(
        0.65,
        7.52,
        "JCVI-syn3.0 (473 genes, irregular shapes) + 19 genes\n→ JCVI-syn3A (493 genes, 543 kbp).",
        ha="left",
        va="bottom",
        fontsize=6.2,
        color=GREY_DARK,
        linespacing=1.28,
    )

    # Middle card: 7 genes required together for normal division
    mid_box = FancyBboxPatch(
        (0.3, 4.10),
        9.4,
        2.45,
        boxstyle="round,pad=0.14,rounding_size=0.25",
        facecolor=GREEN_BG,
        edgecolor=GREEN,
        linewidth=0.9,
        zorder=2,
    )
    ax_b.add_patch(mid_box)
    ax_b.text(
        0.65,
        6.28,
        f"7 genes required together for normal division {_cite(53)}",
        ha="left",
        va="top",
        fontsize=6.8,
        fontweight="bold",
        color=GREEN_TXT,
    )
    ax_b.text(
        0.65,
        4.35,
        "- Known division genes: $\\it{ftsZ}$ and $\\it{sepF}$\n"
        "- 1 unknown-substrate hydrolase\n"
        "- 4 uncharacterised membrane-associated proteins",
        ha="left",
        va="bottom",
        fontsize=6.2,
        color=GREY_DARK,
        linespacing=1.32,
    )

    # Bottom card: Metabolic model & 30 essential genes of unclear function
    bot_box = FancyBboxPatch(
        (0.3, 1.15),
        9.4,
        2.25,
        boxstyle="round,pad=0.14,rounding_size=0.25",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=0.9,
        zorder=2,
    )
    ax_b.add_patch(bot_box)
    ax_b.text(
        0.65,
        3.12,
        f"Metabolic model & remaining unknowns {_cite(55)}",
        ha="left",
        va="top",
        fontsize=6.8,
        fontweight="bold",
        color=ORANGE_TXT,
    )
    ax_b.text(
        0.65,
        1.42,
        "98% of metabolic reactions supported by annotation\n"
        "or experiment, yet 30 essential non-metabolic genes\n"
        "still have unclear function.",
        ha="left",
        va="bottom",
        fontsize=6.2,
        color=GREY_DARK,
        linespacing=1.28,
    )

    ax_b.text(
        5.0,
        0.35,
        "Schematic summary from chapter text (not raw empirical data).",
        ha="center",
        va="center",
        fontsize=6.0,
        fontstyle="italic",
        color=GREY_TXT,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 62.3.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory.")
    args = parser.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.outdir, "fig62_3_minimal_bacterial_genome_reduction")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()