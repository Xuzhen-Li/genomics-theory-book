# FILE: fig60_4_grapevine_structural_variants.py
"""Figure 60.4: Structural variation, clonal heterozygosity and pangenome resources in grapevine.

Schematic drawn for this book from chapter concepts and cited literature
(grapevine diploid heterozygosity, purifying selection, clonal SV accrual,
Tempranillo Blanco chromothripsis-like deletion and grapevine pangenome
resources). Not raw empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.text import Text


MM = 1.0 / 25.4
SEED = 20261126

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
CARD_BG = "#F4F7FB"
PURPLE_BG = "#EFEFF8"
INK = "#1A1A1A"


def _rel_luminance(rgb):
    r_ch, g_ch, b_ch = rgb
    def _linearize(val):
        if val <= 0.03928:
            return val / 12.92
        return ((val + 0.055) / 1.055) ** 2.4
    return 0.2126 * _linearize(r_ch) + 0.7152 * _linearize(g_ch) + 0.0722 * _linearize(b_ch)


def _wcag_contrast(fg_color, bg_color):
    lum1 = _rel_luminance(mcolors.to_rgb(fg_color))
    lum2 = _rel_luminance(mcolors.to_rgb(bg_color))
    hi = max(lum1, lum2)
    lo = min(lum1, lum2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, and overlap; save PNG + SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer)
    margin_px = 2.0

    errors = []
    placed_boxes = []

    for txt in fig.findobj(match=Text):
        if not txt.get_visible():
            continue
        content = txt.get_text()
        if not content or not content.strip():
            continue

        fsize = txt.get_fontsize()
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font too small ({fsize:.2f} pt < 6.0 pt): {content!r}")

        fg_col = txt.get_color()
        bg_col = getattr(txt, "_check_bg", None)
        if bg_col is None:
            bbox_patch = txt.get_bbox_patch()
            if bbox_patch is not None and bbox_patch.get_visible():
                fc = bbox_patch.get_facecolor()
                r_c, g_c, b_c, a_c = mcolors.to_rgba(fc)
                if a_c > 0.5:
                    bg_col = (r_c, g_c, b_c)
        if bg_col is None:
            bg_col = "#FFFFFF"

        ratio = _wcag_contrast(fg_col, bg_col)
        if ratio < 4.5:
            errors.append(
                f"WCAG contrast {ratio:.2f} < 4.5 for {content!r} (fg={fg_col}, bg={bg_col})"
            )

        tb = txt.get_window_extent(renderer)
        if tb.width <= 0.0 or tb.height <= 0.0:
            continue

        if (
            tb.x0 < fig_bbox.x0 + margin_px
            or tb.y0 < fig_bbox.y0 + margin_px
            or tb.x1 > fig_bbox.x1 - margin_px
            or tb.y1 > fig_bbox.y1 - margin_px
        ):
            errors.append(f"Text outside figure bounds: {content!r}")

        ax = txt.axes
        if ax is not None and ax.axison and txt in ax.texts:
            ab = ax.get_window_extent(renderer)
            crosses_x = (tb.x0 < ab.x0 < tb.x1) or (tb.x0 < ab.x1 < tb.x1)
            crosses_y = (tb.y0 < ab.y0 < tb.y1) or (tb.y0 < ab.y1 < tb.y1)
            if crosses_x or crosses_y:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        for prev_txt, pb in placed_boxes:
            ox = min(tb.x1, pb.x1) - max(tb.x0, pb.x0)
            oy = min(tb.y1, pb.y1) - max(tb.y0, pb.y0)
            if ox > 1.5 and oy > 1.5:
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): {content!r} vs {prev_txt!r}")
        placed_boxes.append((content, tb))

    if errors:
        raise ValueError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _add_text(ax, x, y, text, bg="#FFFFFF", **kwargs):
    t = ax.text(x, y, text, **kwargs)
    t._check_bg = bg
    return t


def _draw_down_arrow(ax, x, y0, y1, color=GREY_TXT):
    arr = FancyArrowPatch(
        (x, y0), (x, y1),
        arrowstyle="-|>,head_length=2.8,head_width=1.7",
        color=color, linewidth=1.0, mutation_scale=1.0, zorder=4,
    )
    ax.add_patch(arr)


def build_figure():
    _ = np.random.default_rng(SEED)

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

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="#FFFFFF")

    t_a = fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_a._check_bg = "#FFFFFF"
    t_b = fig.text(0.506, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_b._check_bg = "#FFFFFF"

    # -------------------------------------------------------------------------
    # Panel (a): Diploid heterozygosity, selection & clonal SV accrual
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.025, 0.478, 0.90))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    _add_text(
        ax_a, 50.0, 96.5, "Diploid heterozygosity & clonal SV dynamics",
        color=INK, fontsize=7.9, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_a, 50.0, 91.0, "High allelic divergence shaped by clonal propagation",
        color=GREY_TXT, fontsize=6.3, ha="center", va="center",
    )

    # --- Top card: Phased diploid homologous chromosomes ---
    top_box = FancyBboxPatch(
        (2.0, 63.8), 96.0, 24.0,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=CARD_BG, edgecolor="#C7D6E6", linewidth=0.65, zorder=1,
    )
    ax_a.add_patch(top_box)

    # Haplotype 1 bar
    _add_text(ax_a, 4.5, 83.2, "Hap 1", bg=CARD_BG, color=BLUE, fontsize=6.1, fontweight="bold", ha="left", va="center", zorder=3)
    ax_a.add_patch(FancyBboxPatch((17.0, 81.6), 77.5, 3.2, boxstyle="round,pad=0.0,rounding_size=1.1", facecolor=BLUE, edgecolor="none", zorder=2))
    ax_a.add_patch(Rectangle((33.0, 81.3), 11.0, 3.8, facecolor=GREEN, edgecolor="#FFFFFF", lw=0.6, zorder=3))
    ax_a.add_patch(Rectangle((63.0, 81.3), 13.0, 3.8, facecolor=PURPLE, edgecolor="#FFFFFF", lw=0.6, zorder=3))

    # Haplotype 2 bar
    _add_text(ax_a, 4.5, 76.6, "Hap 2", bg=CARD_BG, color=PURPLE, fontsize=6.1, fontweight="bold", ha="left", va="center", zorder=3)
    ax_a.add_patch(FancyBboxPatch((17.0, 75.0), 16.0, 3.2, boxstyle="round,pad=0.0,rounding_size=1.0", facecolor="#6C9AC4", edgecolor="none", zorder=2))
    ax_a.add_patch(Rectangle((33.0, 75.0), 11.0, 3.2, facecolor=RED_BG, edgecolor=RED, lw=0.6, ls="--", zorder=3))
    ax_a.add_patch(FancyBboxPatch((44.0, 75.0), 50.5, 3.2, boxstyle="round,pad=0.0,rounding_size=1.0", facecolor="#6C9AC4", edgecolor="none", zorder=2))
    ax_a.add_patch(Rectangle((63.0, 74.7), 13.0, 3.8, facecolor=ORANGE, edgecolor="#FFFFFF", lw=0.6, zorder=3))

    # Feature tags directly under haplotype bars
    _add_text(ax_a, 38.5, 71.2, "Hemizygous gene", bg=CARD_BG, color=RED_TXT, fontsize=6.0, ha="center", va="center", zorder=3)
    _add_text(ax_a, 69.5, 71.2, "Het. coding SV / inv.", bg=CARD_BG, color=ORANGE_TXT, fontsize=6.0, ha="center", va="center", zorder=3)

    # Concise grounded cultivar facts cleanly padded inside top card
    _add_text(
        ax_a, 50.0, 66.6,
        "Pinot Noir: 11.2% diff. · Chardonnay: 1 in 7 hemizygous · Phased SVs",
        bg=CARD_BG, color=INK, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    # --- Middle row: Purifying selection vs. Clonal accrual ---
    sel_bg = "#FCF7F7"
    sel_box = FancyBboxPatch(
        (2.0, 35.5), 46.5, 25.3,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=sel_bg, edgecolor="#DFB3B3", linewidth=0.65, zorder=1,
    )
    ax_a.add_patch(sel_box)
    _add_text(ax_a, 25.25, 57.2, "Purifying selection", bg=sel_bg, color=RED_TXT, fontsize=6.5, fontweight="bold", ha="center", va="center", zorder=3)
    _add_text(ax_a, 25.25, 50.2, "Strong selection acts", bg=sel_bg, color=INK, fontsize=6.0, ha="center", va="center", zorder=3)
    _add_text(ax_a, 25.25, 44.8, "against SVs, especially", bg=sel_bg, color=INK, fontsize=6.0, ha="center", va="center", zorder=3)
    _add_text(ax_a, 25.25, 39.4, "inversions & translocations", bg=sel_bg, color=INK, fontsize=6.0, ha="center", va="center", zorder=3)

    cln_bg = GREEN_BG
    cln_box = FancyBboxPatch(
        (51.5, 35.5), 46.5, 25.3,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=cln_bg, edgecolor="#9ECBB9", linewidth=0.65, zorder=1,
    )
    ax_a.add_patch(cln_box)
    _add_text(ax_a, 74.75, 57.2, "Clonal propagation", bg=cln_bg, color=GREEN_TXT, fontsize=6.5, fontweight="bold", ha="center", va="center", zorder=3)
    _add_text(ax_a, 74.75, 50.2, "SVs accrue as recessive", bg=cln_bg, color=INK, fontsize=6.0, ha="center", va="center", zorder=3)
    _add_text(ax_a, 74.75, 44.8, "heterozygotes in clones", bg=cln_bg, color=INK, fontsize=6.0, ha="center", va="center", zorder=3)
    _add_text(ax_a, 74.75, 39.4, "1,620 markers (15 clones)", bg=cln_bg, color=GREEN_TXT, fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=3)

    # Wild-cultivated divergence outlier banner
    div_box = FancyBboxPatch(
        (2.0, 26.2), 96.0, 6.8,
        boxstyle="round,pad=0.0,rounding_size=1.4",
        facecolor=BLUE_BG, edgecolor="#9BB7D6", linewidth=0.6, zorder=1,
    )
    ax_a.add_patch(div_box)
    _add_text(
        ax_a, 50.0, 29.6,
        "Wild–cultivated SV outliers: sex-determination & berry-colour loci",
        bg=BLUE_BG, color=INK, fontsize=6.1, fontweight="bold", ha="center", va="center", zorder=3,
    )

    # --- Bottom card: Tempranillo Blanco chromothripsis-like deletion ---
    tb_box = FancyBboxPatch(
        (2.0, 2.5), 96.0, 21.0,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=ORANGE_BG, edgecolor="#E2B480", linewidth=0.7, zorder=1,
    )
    ax_a.add_patch(tb_box)
    _add_text(
        ax_a, 50.0, 20.0, "Tempranillo Blanco: chromothripsis-like somatic loss",
        bg=ORANGE_BG, color=ORANGE_TXT, fontsize=6.4, fontweight="bold", ha="center", va="center", zorder=3,
    )

    # Wide, tall deletion segment so the label fits comfortably inside the dashed box
    ax_a.add_patch(Rectangle((5.0, 12.2), 14.0, 4.2, facecolor=PURPLE, edgecolor="none", zorder=2))
    ax_a.add_patch(Rectangle((19.0, 12.2), 38.0, 4.2, facecolor=RED_BG, edgecolor=RED, lw=0.75, ls="--", zorder=2))
    ax_a.add_patch(Rectangle((57.0, 12.2), 11.0, 4.2, facecolor=PURPLE, edgecolor="none", zorder=2))
    _add_text(
        ax_a, 38.0, 14.3, "−313 genes (incl. MYB)",
        bg=RED_BG, color=RED_TXT, fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=3,
    )
    _add_text(
        ax_a, 83.0, 14.3, "Berry-colour loss",
        bg=ORANGE_BG, color=INK, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    _add_text(
        ax_a, 50.0, 6.6,
        "Hemizygous deletion; no sexual transmission (low gamete viability)",
        bg=ORANGE_BG, color=INK, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    # -------------------------------------------------------------------------
    # Panel (b): Grapevine genomic resources & Grapepan v.1.0 heritability gain
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.510, 0.352, 0.475, 0.573))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    _add_text(
        ax_b, 50.0, 94.5, "Grapevine genome & pangenome resources",
        color=INK, fontsize=7.9, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_b, 50.0, 86.0, "From homozygous drafts to SV-aware pangenomes",
        color=GREY_TXT, fontsize=6.3, ha="center", va="center",
    )

    # 4-tier resource progression stack
    tiers = (
        (
            64.0, 16.5, "#F7F8FA", "#C8CFD6", INK,
            "1. Early homozygous & phased references",
            "3 ancestral genomes; Pinot Noir (11.2% diff.); Cabernet Sauvignon",
        ),
        (
            44.0, 14.5, CARD_BG, "#A8C3DF", BLUE,
            "2. PN_T2T complete reference genome",
            "Telomere-to-telomere complete grapevine reference assembly",
        ),
        (
            22.0, 16.5, GREEN_BG, "#9ECBB9", GREEN_TXT,
            "3. Wild North American super-pangenome (9 genomes)",
            "Reference-unbiased: sex, Pierce’s disease resistance & salt tolerance",
        ),
        (
            1.5, 15.0, PURPLE_BG, "#B5B2D6", PURPLE,
            "4. Grapepan v.1.0 (236,449 grapevine SVs)",
            "SV-enabled pangenome improving trait heritability estimates",
        ),
    )
    for y0, h, bg_c, bd_c, title_c, title_s, desc_s in tiers:
        box = FancyBboxPatch(
            (2.0, y0), 96.0, h,
            boxstyle="round,pad=0.0,rounding_size=1.8",
            facecolor=bg_c, edgecolor=bd_c, linewidth=0.7, zorder=2,
        )
        ax_b.add_patch(box)
        _add_text(
            ax_b, 5.0, y0 + h * 0.67, title_s, bg=bg_c,
            color=title_c, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=3,
        )
        _add_text(
            ax_b, 5.0, y0 + h * 0.28, desc_s, bg=bg_c,
            color=INK, fontsize=6.0, ha="left", va="center", zorder=3,
        )

    _draw_down_arrow(ax_b, 50.0, 63.6, 58.9, GREY_TXT)
    _draw_down_arrow(ax_b, 50.0, 43.6, 38.9, GREY_TXT)
    _draw_down_arrow(ax_b, 50.0, 21.6, 16.9, GREY_TXT)

    # Bottom quantitative bar chart: Grapepan v.1.0 relative heritability gain (+22.78%)
    t_sub = fig.text(
        0.525, 0.292, "Grapepan v.1.0: average heritability gain from including SVs",
        fontsize=6.9, fontweight="bold", color=INK, ha="left", va="bottom",
    )
    t_sub._check_bg = "#FFFFFF"

    ax_her = fig.add_axes((0.635, 0.095, 0.340, 0.178))

    y_h = np.array((0.0, 1.0))
    ax_her.barh(0.0, 100.0, height=0.52, color=GREY_BAND, edgecolor="none", zorder=3)
    ax_her.barh(1.0, 100.0, height=0.52, color=BLUE_BG, edgecolor="none", zorder=3)
    ax_her.barh(1.0, 22.78, left=100.0, height=0.52, color=PURPLE, edgecolor="none", zorder=4)
    ax_her.axvline(100.0, color=GREY_TXT, lw=0.7, ls="--", zorder=5)

    ax_her.set_xlim(0.0, 178.0)
    ax_her.set_ylim(-0.55, 1.55)
    ax_her.set_yticks(y_h)
    ax_her.set_yticklabels(("Without SVs\n(baseline)", "With SVs\n(Grapepan v.1.0)"), fontsize=6.2, color=INK)
    ax_her.set_xticks((0.0, 50.0, 100.0, 150.0))
    ax_her.set_xticklabels(("0%", "50%", "100%", "150%"))
    ax_her.tick_params(axis="x", labelsize=6.4, length=2.5, width=0.5)
    ax_her.tick_params(axis="y", length=0.0, pad=3.0)
    ax_her.set_xlabel("Relative estimated heritability (baseline = 100%)", fontsize=6.6, color=INK, labelpad=2.5)
    ax_her.spines["top"].set_visible(False)
    ax_her.spines["right"].set_visible(False)

    _add_text(
        ax_her, 103.5, 0.0, "100% (ref.)",
        color=GREY_TXT, fontsize=6.1, ha="left", va="center", zorder=5,
    )
    _add_text(
        ax_her, 126.0, 1.0, "+22.78% avg.",
        color=PURPLE, fontsize=6.4, fontweight="bold", ha="left", va="center", zorder=5,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx and sys.argv[arg_idx].strip() else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig60_4_grapevine_structural_variants")
    check_and_save(fig, out_stem)
    plt.close(fig)
    print(f"Saved {out_stem}.png and {out_stem}.svg")


if __name__ == "__main__":
    main()