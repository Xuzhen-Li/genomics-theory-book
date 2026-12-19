# FILE: fig60_2_complete_chromosome.py
"""Figure 60.2: Architecture of a complete human chromosome.

Schematic drawn for this book from chapter concepts and cited literature
(T2T chromosome 8 and T2T-CHM13 complete genome annotations). Not raw
empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon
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


def build_figure():
    rng = np.random.default_rng(SEED)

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
    t_b = fig.text(0.505, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_b._check_bg = "#FFFFFF"

    # -------------------------------------------------------------------------
    # Panel (a): Gapless T2T assembly of human chromosome 8
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.025, 0.475, 0.90))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    _add_text(
        ax_a, 50.0, 96.5, "Gapless human chromosome 8 (T2T)",
        color=INK, fontsize=8.0, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_a, 50.0, 90.8, "Complete telomere-to-telomere assembly (5 gaps closed)",
        color=GREY_TXT, fontsize=6.3, ha="center", va="center",
    )

    # Gap-closure comparison strip
    _add_text(ax_a, 2.5, 83.2, "Prior ref.", color=GREY_TXT, fontsize=6.2, ha="left", va="center")
    _add_text(ax_a, 2.5, 76.2, "T2T chr8", color=BLUE, fontsize=6.2, fontweight="bold", ha="left", va="center")

    # Prior reference bar with 5 unresolved gaps
    prior_segs = (
        (19.0, 26.0),
        (28.0, 38.2),
        (42.2, 53.2),
        (55.2, 65.5),
        (67.5, 75.0),
        (77.0, 81.8),
    )
    for sx0, sx1 in prior_segs:
        ax_a.add_patch(Rectangle((sx0, 81.8), sx1 - sx0, 2.8, facecolor=GREY_BAND, edgecolor="none", zorder=2))
    gap_centers = (27.0, 40.2, 54.2, 66.5, 76.0)
    for gx in gap_centers:
        ax_a.plot((gx, gx), (81.4, 85.0), color=RED, lw=0.9, zorder=3)
    _add_text(ax_a, 85.2, 83.2, "5 gaps", color=RED_TXT, fontsize=6.0, ha="left", va="center")

    # Continuous gapless T2T chr8 strip
    ax_a.add_patch(Rectangle((19.0, 74.8), 62.8, 2.8, facecolor=BLUE, edgecolor="none", zorder=2))
    ax_a.add_patch(Rectangle((18.0, 74.3), 1.2, 3.8, facecolor=INK, edgecolor="none", zorder=3))
    ax_a.add_patch(Rectangle((81.6, 74.3), 1.2, 3.8, facecolor=INK, edgecolor="none", zorder=3))
    _add_text(ax_a, 85.2, 76.2, "Gapless", color=BLUE, fontsize=6.0, fontweight="bold", ha="left", va="center")

    # --- Schematic ideogram of human chromosome 8 ---
    cy = 50.5
    ch = 7.6

    p_arm = FancyBboxPatch(
        (6.0, cy - ch / 2.0), 27.5, ch,
        boxstyle="round,pad=0.0,rounding_size=2.6",
        facecolor="#F2F4F7", edgecolor="#555555", linewidth=0.8, zorder=2,
    )
    ax_a.add_patch(p_arm)

    q_arm = FancyBboxPatch(
        (40.5, cy - ch / 2.0), 53.5, ch,
        boxstyle="round,pad=0.0,rounding_size=2.6",
        facecolor="#F2F4F7", edgecolor="#555555", linewidth=0.8, zorder=2,
    )
    ax_a.add_patch(q_arm)

    bands = ((9.5, 12.2), (21.0, 26.5), (45.0, 50.0), (55.5, 60.0), (74.0, 79.5), (84.0, 88.5))
    for bx0, bx1 in bands:
        ax_a.add_patch(
            Rectangle((bx0, cy - ch / 2.0 + 0.4), bx1 - bx0, ch - 0.8, facecolor="#DFE4EC", edgecolor="none", zorder=2.5)
        )

    # Telomere end-caps
    ax_a.add_patch(Rectangle((5.4, cy - 2.6), 1.4, 5.2, facecolor=INK, edgecolor="none", zorder=4))
    ax_a.add_patch(Rectangle((93.2, cy - 2.6), 1.4, 5.2, facecolor=INK, edgecolor="none", zorder=4))

    # Centromeric constriction (2.08-Mb alpha-satellite array)
    cen_poly = Polygon(
        ((33.2, cy + ch / 2.0 - 0.4), (37.0, cy + 2.2), (40.8, cy + ch / 2.0 - 0.4),
         (40.8, cy - ch / 2.0 + 0.4), (37.0, cy - 2.2), (33.2, cy - ch / 2.0 + 0.4)),
        closed=True, facecolor=BLUE, edgecolor="#145380", linewidth=0.85, zorder=4,
    )
    ax_a.add_patch(cen_poly)

    # Landmark 1: 644-kb beta-defensin CNP on 8p
    ax_a.add_patch(
        Rectangle((14.2, cy - ch / 2.0 + 0.3), 3.6, ch - 0.6, facecolor=ORANGE, edgecolor="#9C4D00", linewidth=0.6, zorder=4)
    )
    ax_a.plot((16.0, 16.0), (cy + ch / 2.0 + 0.5, 60.0), color=ORANGE_TXT, lw=0.85, zorder=5)
    _add_text(
        ax_a, 22.0, 64.8, "644-kb β-defensin\ncopy-number polymorphism",
        color=ORANGE_TXT, fontsize=6.2, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Landmark 2: 2.08-Mb centromeric alpha-satellite array
    zoom_box = Rectangle(
        (32.5, cy - ch / 2.0 - 1.5), 9.0, ch + 3.0,
        facecolor="none", edgecolor=BLUE, linewidth=0.8, linestyle="--", zorder=5,
    )
    ax_a.add_patch(zoom_box)
    ax_a.plot((37.0, 37.0), (cy - ch / 2.0 - 1.6, 39.2), color=BLUE, lw=0.85, zorder=5)
    _add_text(
        ax_a, 37.0, 34.4, "2.08-Mb centromeric\nα-satellite array (zoom in b)",
        color=BLUE, fontsize=6.2, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Landmark 3: 863-kb VNTR at 8q21.2
    ax_a.add_patch(
        Rectangle((66.0, cy - ch / 2.0 + 0.3), 4.0, ch - 0.6, facecolor=GREEN, edgecolor=GREEN_TXT, linewidth=0.6, zorder=4)
    )
    ax_a.plot((68.0, 68.0), (cy + ch / 2.0 + 0.5, 60.0), color=GREEN_TXT, lw=0.85, zorder=5)
    _add_text(
        ax_a, 71.0, 64.8, "863-kb VNTR\nat 8q21.2",
        color=GREEN_TXT, fontsize=6.2, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Telomere labels
    _add_text(ax_a, 10.5, 42.5, "8p telomere", color=GREY_TXT, fontsize=6.0, ha="center", va="center")
    _add_text(ax_a, 87.5, 42.5, "8q telomere", color=GREY_TXT, fontsize=6.0, ha="center", va="center")

    # --- Bottom summary card: T2T-CHM13 whole-genome context ---
    card = FancyBboxPatch(
        (2.0, 2.5), 96.0, 24.5,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=CARD_BG, edgecolor="#C7D6E6", linewidth=0.65, zorder=1,
    )
    ax_a.add_patch(card)

    _add_text(
        ax_a, 50.0, 23.4, "T2T-CHM13 complete genome context (all chr except Y)",
        bg=CARD_BG, color=INK, fontsize=6.4, fontweight="bold", ha="center", va="center", zorder=3,
    )

    tiles = (
        (17.5, BLUE, "3.055 Gb", "Complete assembly", "8% newly finished"),
        (50.0, PURPLE, "~200 Mb", "Newly added DNA", "centromeres & SDs"),
        (82.5, GREEN_TXT, "1,956", "Gene predictions", "99 protein-coding"),
    )
    for tx, tcol, big_num, line1, line2 in tiles:
        _add_text(ax_a, tx, 16.4, big_num, bg=CARD_BG, color=tcol, fontsize=8.0, fontweight="bold", ha="center", va="center", zorder=3)
        _add_text(ax_a, tx, 10.7, line1, bg=CARD_BG, color=INK, fontsize=6.1, ha="center", va="center", zorder=3)
        _add_text(ax_a, tx, 6.2, line2, bg=CARD_BG, color=GREY_TXT, fontsize=6.0, ha="center", va="center", zorder=3)

    for dx in (34.0, 66.0):
        ax_a.plot((dx, dx), (5.0, 19.8), color="#D2DCE8", lw=0.6, zorder=2)

    # -------------------------------------------------------------------------
    # Panel (b): Centromeric array zoom + T2T-CHM13 repeat & SD annotations
    # -------------------------------------------------------------------------
    # b1: Methylation & CENP-A enrichment signal across 2.08-Mb alpha-satellite array
    ax_meth = fig.add_axes((0.578, 0.625, 0.40, 0.270))
    ax_meth.set_title("Chr8 α-satellite centromere zoom (schematic)", fontsize=7.8, fontweight="bold", color=INK, pad=6.0)

    x_mb = np.linspace(0.0, 2.08, 420)
    dip_center = 0.86
    dip_half = 0.0365  # 73 kb = 0.073 Mb

    noise = rng.normal(0.0, 0.022, size=x_mb.size)
    kernel = np.ones(5) / 5.0
    smooth_noise = np.convolve(noise, kernel, mode="same")
    meth = 0.83 - 0.66 * np.exp(-0.5 * ((x_mb - dip_center) / 0.038) ** 2) + smooth_noise
    meth = np.clip(meth, 0.08, 0.96)

    cenpa = 0.05 + 0.87 * np.exp(-0.5 * ((x_mb - dip_center) / 0.031) ** 2) + 0.35 * np.abs(smooth_noise)
    cenpa = np.clip(cenpa, 0.02, 0.96)

    ax_meth.axvspan(dip_center - dip_half, dip_center + dip_half, color=ORANGE_BG, zorder=1)
    ax_meth.axvline(dip_center - dip_half, color=ORANGE, lw=0.65, ls="--", zorder=2)
    ax_meth.axvline(dip_center + dip_half, color=ORANGE, lw=0.65, ls="--", zorder=2)

    ax_meth.fill_between(x_mb, 0.0, meth, color=BLUE_BG, alpha=0.55, zorder=2)
    ax_meth.plot(x_mb, meth, color=BLUE, lw=1.25, label="CpG methylation", zorder=4)
    ax_meth.fill_between(x_mb, 0.0, cenpa, color=RED_BG, alpha=0.70, zorder=3)
    ax_meth.plot(x_mb, cenpa, color=RED, lw=1.25, label="CENP-A nucleosomes", zorder=5)

    ax_meth.set_xlim(0.0, 2.08)
    ax_meth.set_ylim(0.0, 1.26)
    ax_meth.set_xticks((0.0, 0.5, 1.0, 1.5, 2.0))
    ax_meth.set_xticklabels(("", "", "", "", ""))
    ax_meth.set_yticks((0.0, 0.5, 1.0))
    ax_meth.tick_params(axis="both", labelsize=6.5, length=2.5, width=0.5)
    ax_meth.set_ylabel("Relative signal", fontsize=7.0, color=INK)
    ax_meth.spines["top"].set_visible(False)
    ax_meth.spines["right"].set_visible(False)

    leg = ax_meth.legend(
        loc="upper right", frameon=False, ncol=2, fontsize=6.2,
        handlelength=1.4, columnspacing=0.9, handletextpad=0.4,
        bbox_to_anchor=(1.0, 1.05),
    )
    for leg_txt in leg.get_texts():
        leg_txt._check_bg = "#FFFFFF"

    ann = ax_meth.annotate(
        "73-kb hypomethylated\nCENP-A-enriched dip",
        xy=(dip_center + dip_half + 0.015, 0.42),
        xytext=(1.10, 0.35),
        fontsize=6.1,
        fontweight="bold",
        color=RED_TXT,
        va="center",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor="#E6B8B7", linewidth=0.5),
        arrowprops=dict(arrowstyle="-|>", color=RED_TXT, lw=0.85, shrinkA=1.0, shrinkB=1.0),
        zorder=6,
    )
    ann._check_bg = "#FFFFFF"

    # b2: Layered higher-order repeat (HOR) symmetry track
    ax_hor = fig.add_axes((0.578, 0.480, 0.40, 0.118))
    ax_hor.set_xlim(0.0, 2.08)
    ax_hor.set_ylim(0.0, 10.0)
    ax_hor.spines["top"].set_visible(False)
    ax_hor.spines["right"].set_visible(False)
    ax_hor.spines["left"].set_visible(False)
    ax_hor.set_yticks(())
    ax_hor.set_xticks((0.0, 0.5, 1.0, 1.5, 2.0))
    ax_hor.set_xticklabels(("0", "0.5", "1.0", "1.5", "2.0"))
    ax_hor.tick_params(axis="x", labelsize=6.5, length=2.5, width=0.5)
    ax_hor.set_xlabel("Position along chr8 α-satellite array (Mb)", fontsize=6.8, color=INK, labelpad=2.0)

    hor_layers = (
        (0.00, 0.25, GREY_BAND),
        (0.25, 0.52, "#8B88B8"),
        (0.52, 1.56, BLUE),
        (1.56, 1.83, "#8B88B8"),
        (1.83, 2.08, GREY_BAND),
    )
    for hx0, hx1, hcol in hor_layers:
        ax_hor.add_patch(Rectangle((hx0, 1.2), hx1 - hx0, 4.4, facecolor=hcol, edgecolor="#FFFFFF", lw=0.4, zorder=2))
    ax_hor.add_patch(
        Rectangle((dip_center - dip_half, 1.2), 2.0 * dip_half, 4.4, facecolor=RED, edgecolor="#FFFFFF", lw=0.4, zorder=3)
    )
    _add_text(
        ax_hor, 1.04, 8.0, "Layered HOR symmetry (>2.2× satellite mutation rate)",
        color=INK, fontsize=6.1, ha="center", va="center", zorder=4,
    )
    _add_text(
        ax_hor, 0.125, 3.4, "Flank", bg=GREY_BAND, color=INK, fontsize=6.0, ha="center", va="center", zorder=4,
    )
    _add_text(
        ax_hor, 1.955, 3.4, "Flank", bg=GREY_BAND, color=INK, fontsize=6.0, ha="center", va="center", zorder=4,
    )
    _add_text(
        ax_hor, 1.24, 3.4, "Active α-sat HOR", bg=BLUE, color="#FFFFFF", fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=4,
    )

    # Subheader for T2T-CHM13 whole-genome repeat & SD annotations
    t_sub = fig.text(
        0.545, 0.322, "T2T-CHM13 whole-genome repeat & SD annotations",
        fontsize=7.2, fontweight="bold", color=INK, ha="left", va="bottom",
    )
    t_sub._check_bg = "#FFFFFF"

    # b3: T2T-CHM13 segmental duplication & pericentromeric repeat annotations
    ax_ann = fig.add_axes((0.678, 0.105, 0.302, 0.195))

    y_pos = np.array((0.0, 1.0))
    vals = np.array((6.2, 7.0))
    bar_cols = (BLUE, PURPLE)

    ax_ann.barh(y_pos, vals, height=0.52, color=bar_cols, edgecolor="none", zorder=3)
    # Mark prior GRCh38 segmental duplication fraction (5.4%) on top bar
    ax_ann.plot((5.4, 5.4), (0.74, 1.26), color="#FFFFFF", lw=1.2, ls="--", zorder=4)

    ax_ann.set_xlim(0.0, 22.0)
    ax_ann.set_ylim(-0.55, 1.55)
    ax_ann.set_yticks((0.0, 1.0))
    ax_ann.set_yticklabels(("Pericentromeric &\ncentromeric repeats", "Segmental\nduplications"), fontsize=6.3, color=INK)
    ax_ann.set_xticks((0.0, 5.0, 10.0, 15.0, 20.0))
    ax_ann.tick_params(axis="x", labelsize=6.5, length=2.5, width=0.5)
    ax_ann.tick_params(axis="y", length=0.0)
    ax_ann.set_xlabel("Share of T2T-CHM13 genome (%)", fontsize=6.8, color=INK, labelpad=2.5)
    ax_ann.spines["top"].set_visible(False)
    ax_ann.spines["right"].set_visible(False)

    _add_text(
        ax_ann, 7.5, 1.0, "7.0% (218 Mbp; from 5.4%)",
        color=PURPLE, fontsize=6.0, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_ann, 6.7, 0.0, "6.2% (189.9 Mb)",
        color=BLUE, fontsize=6.0, fontweight="bold", ha="left", va="center", zorder=4,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx and sys.argv[arg_idx].strip() else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig60_2_complete_chromosome")
    check_and_save(fig, out_stem)
    plt.close(fig)
    print(f"Saved {out_stem}.png and {out_stem}.svg")


if __name__ == "__main__":
    main()