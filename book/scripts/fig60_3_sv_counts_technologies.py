# FILE: fig60_3_sv_counts_technologies.py
"""Figure 60.3: Structural variant counts across sequencing technologies and benchmarks.

Illustrative summary diagram drawn for this book from chapter concepts and
cited values (multi-platform trio discovery, population-scale long-read
sequencing, pangenome short-read inference and Genome in a Bottle HG002 Tier 1
germline benchmark). Not raw empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.patches import FancyBboxPatch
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

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="#FFFFFF")

    t_a = fig.text(0.014, 0.936, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_a._check_bg = "#FFFFFF"
    t_b = fig.text(0.580, 0.936, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_b._check_bg = "#FFFFFF"

    ta_title = fig.text(
        0.028, 0.880, "Per-genome SV discovery across platforms (≥50 bp)",
        fontsize=7.8, fontweight="bold", color=INK, ha="left", va="bottom",
    )
    ta_title._check_bg = "#FFFFFF"

    tb_title = fig.text(
        0.594, 0.880, "GIAB HG002 Tier 1 benchmark (≥50 bp)",
        fontsize=7.8, fontweight="bold", color=INK, ha="left", va="bottom",
    )
    tb_title._check_bg = "#FFFFFF"

    # -------------------------------------------------------------------------
    # Panel (a): Per-genome structural-variant counts across technologies
    # -------------------------------------------------------------------------
    # Generous left margin (0.195) so multi-line y-tick labels stay well inside bounds
    ax_a = fig.add_axes((0.195, 0.285, 0.365, 0.555))

    y_main = np.array((4.25, 3.05, 1.85))
    v_main = np.array((27622.0, 26115.0, 22636.0))
    c_main = (BLUE, PURPLE, BLUE)
    ax_a.barh(y_main, v_main, height=0.62, color=c_main, edgecolor="none", zorder=3)

    # Sub-bars showing the exact cited insertion & deletion medians for 3,622 Icelanders
    y_sub = np.array((1.05, 0.35))
    v_sub = np.array((13353.0, 9474.0))
    c_sub = (GREEN, ORANGE)
    ax_a.barh(y_sub, v_sub, height=0.44, color=c_sub, edgecolor="none", zorder=3)

    # Light background tint behind the Icelandic cohort group
    ax_a.axhspan(-0.02, 2.30, color="#F7F9FB", zorder=0)

    ax_a.set_xlim(0.0, 44500.0)
    ax_a.set_ylim(-0.15, 4.88)
    ax_a.set_xticks((0.0, 10000.0, 20000.0, 30000.0, 40000.0))
    ax_a.set_xticklabels(("0", "10,000", "20,000", "30,000", "40,000"))
    ax_a.set_yticks((4.25, 3.05, 1.85, 1.05, 0.35))
    ax_a.set_yticklabels(
        (
            "Multi-platform\n(3 trios)",
            "Short-read pangenome\n(130 assemblies)",
            "Long-read cohort\n(3,622 Icelanders)",
            "– Insertions (median)",
            "– Deletions (median)",
        ),
        fontsize=6.3,
        color=INK,
    )
    ax_a.tick_params(axis="x", labelsize=6.5, length=2.5, width=0.5)
    ax_a.tick_params(axis="y", length=0.0, pad=3.0)
    ax_a.set_xlabel("Structural variants per human genome (count)", fontsize=7.0, color=INK, labelpad=3.0)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    # Crisp value labels strictly inside ax_a bounds with generous right-side headroom
    _add_text(
        ax_a, 28350.0, 4.40, "27,622",
        color=BLUE, fontsize=6.5, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 28350.0, 3.96, "+156 inversions",
        color=GREY_TXT, fontsize=6.0, ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 26850.0, 3.20, "26,115",
        color=PURPLE, fontsize=6.5, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 26850.0, 2.76, "per individual",
        color=GREY_TXT, fontsize=6.0, ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 23350.0, 1.85, "22,636 (median)",
        bg="#F7F9FB", color=BLUE, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 14100.0, 1.05, "13,353",
        bg="#F7F9FB", color=GREEN_TXT, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_a, 10200.0, 0.35, "9,474",
        bg="#F7F9FB", color=ORANGE_TXT, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=4,
    )

    # Bottom context strip under Panel (a) with separate header + body lines (zero horizontal collision risk)
    ax_anote = fig.add_axes((0.028, 0.024, 0.532, 0.152))
    ax_anote.set_xlim(0.0, 100.0)
    ax_anote.set_ylim(0.0, 100.0)
    ax_anote.axis("off")

    a_card = FancyBboxPatch(
        (0.0, 3.0), 100.0, 94.0,
        boxstyle="round,pad=0.0,rounding_size=2.0",
        facecolor=CARD_BG, edgecolor="#C7D6E6", linewidth=0.65, zorder=1,
    )
    ax_anote.add_patch(a_card)
    _add_text(
        ax_anote, 3.0, 77.5, "Technology gap vs. standard short-read studies",
        bg=CARD_BG, color=BLUE, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=3,
    )
    _add_text(
        ax_anote, 3.0, 48.0, "Multi-platform discovery yields a 3–7× increase over most standard",
        bg=CARD_BG, color=INK, fontsize=6.0, ha="left", va="center", zorder=3,
    )
    _add_text(
        ax_anote, 3.0, 21.0, "high-throughput sequencing studies (including the 1000 Genomes Project).",
        bg=CARD_BG, color=INK, fontsize=6.0, ha="left", va="center", zorder=3,
    )

    # -------------------------------------------------------------------------
    # Panel (b): Genome in a Bottle HG002 Tier 1 germline benchmark
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.655, 0.398, 0.325, 0.442))

    x_b = np.array((0.0, 1.0))
    v_b = np.array((5262.0, 4095.0))
    c_b = (GREEN, ORANGE)
    ax_b.bar(x_b, v_b, width=0.50, color=c_b, edgecolor="none", zorder=3)

    ax_b.set_xlim(-0.62, 1.62)
    ax_b.set_ylim(0.0, 6800.0)
    ax_b.set_xticks((0.0, 1.0))
    ax_b.set_xticklabels(("Insertions\n(≥50 bp)", "Deletions\n(≥50 bp)"), fontsize=6.8, color=INK)
    ax_b.set_yticks((0.0, 2000.0, 4000.0, 6000.0))
    ax_b.set_yticklabels(("0", "2,000", "4,000", "6,000"))
    ax_b.tick_params(axis="both", labelsize=6.5, length=2.5, width=0.5)
    ax_b.set_ylabel("Germline SV calls (count)", fontsize=7.0, color=INK)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    _add_text(
        ax_b, 0.0, 5520.0, "5,262",
        color=GREEN_TXT, fontsize=7.4, fontweight="bold", ha="center", va="bottom", zorder=4,
    )
    _add_text(
        ax_b, 1.0, 4350.0, "4,095",
        color=ORANGE_TXT, fontsize=7.4, fontweight="bold", ha="center", va="bottom", zorder=4,
    )

    # Bottom summary card for Panel (b) giving exact GIAB Tier 1 benchmark context
    ax_bnote = fig.add_axes((0.594, 0.024, 0.388, 0.264))
    ax_bnote.set_xlim(0.0, 100.0)
    ax_bnote.set_ylim(0.0, 100.0)
    ax_bnote.axis("off")

    b_card = FancyBboxPatch(
        (0.0, 2.0), 100.0, 96.0,
        boxstyle="round,pad=0.0,rounding_size=2.0",
        facecolor="#F7F8FA", edgecolor="#D0D7DE", linewidth=0.65, zorder=1,
    )
    ax_bnote.add_patch(b_card)

    _add_text(
        ax_bnote, 50.0, 86.0, "Benchmark scope & purpose",
        bg="#F7F8FA", color=INK, fontsize=6.5, fontweight="bold", ha="center", va="center", zorder=3,
    )

    ax_bnote.add_patch(
        FancyBboxPatch(
            (4.0, 42.5), 43.5, 32.0,
            boxstyle="round,pad=0.0,rounding_size=1.8",
            facecolor=GREEN_BG, edgecolor="#A3D5C3", linewidth=0.55, zorder=2,
        )
    )
    _add_text(
        ax_bnote, 25.75, 65.5, "2.51 Gbp",
        bg=GREEN_BG, color=GREEN_TXT, fontsize=7.2, fontweight="bold", ha="center", va="center", zorder=3,
    )
    _add_text(
        ax_bnote, 25.75, 50.0, "Tier 1 high-conf. span",
        bg=GREEN_BG, color=INK, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    ax_bnote.add_patch(
        FancyBboxPatch(
            (52.5, 42.5), 43.5, 32.0,
            boxstyle="round,pad=0.0,rounding_size=1.8",
            facecolor=ORANGE_BG, edgecolor="#E5BD90", linewidth=0.55, zorder=2,
        )
    )
    _add_text(
        ax_bnote, 74.25, 65.5, "HG002 (≥50 bp)",
        bg=ORANGE_BG, color=ORANGE_TXT, fontsize=6.7, fontweight="bold", ha="center", va="center", zorder=3,
    )
    _add_text(
        ax_bnote, 74.25, 50.0, "Germline truth set",
        bg=ORANGE_BG, color=INK, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    _add_text(
        ax_bnote, 50.0, 26.5, "Sequence-resolved truth set to quantify false",
        bg="#F7F8FA", color=GREY_TXT, fontsize=6.0, ha="center", va="center", zorder=3,
    )
    _add_text(
        ax_bnote, 50.0, 13.5, "positives & false negatives across SV callers",
        bg="#F7F8FA", color=GREY_TXT, fontsize=6.0, ha="center", va="center", zorder=3,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx and sys.argv[arg_idx].strip() else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig60_3_sv_counts_technologies")
    check_and_save(fig, out_stem)
    plt.close(fig)
    print(f"Saved {out_stem}.png and {out_stem}.svg")


if __name__ == "__main__":
    main()