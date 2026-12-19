# FILE: fig46_1_hamiltons_rule_levels.py
"""Figure 46.1: Hamilton's rule and the kin-selection versus multilevel-selection debate.

Schematic and illustrative theoretical diagram drawn from Chapter 46 concepts
(Hamilton's rule rb - c > 0, special vs general regression formulations,
lifetime monogamy threshold r_s = r_o = 0.5, and kin-selection vs multilevel
selection / contextual-analysis perspectives in group-structured populations;
not raw empirical data).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from matplotlib.colors import to_rgba

SEED = 20261126
MM = 1.0 / 25.4

# House color palette (STYLE_SPEC_batch6_v1.md)
BLUE = "#1F72AE"
BLUE_TXT = "#145382"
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
GREY_BG = "#F2F2F2"
DARK_TXT = "#1A1A1A"
WHITE = "#FFFFFF"


def _rel_luminance(rgb):
    """Compute WCAG 2.1 relative luminance for an (r, g, b) triple in 0..1."""
    r_val, g_val, b_val = rgb
    lin = tuple(
        c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        for c in (r_val, g_val, b_val)
    )
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_on_white(rgba):
    """Alpha-composite an RGBA tuple onto solid white."""
    r_val, g_val, b_val, a_val = rgba
    return (
        r_val * a_val + (1.0 - a_val),
        g_val * a_val + (1.0 - a_val),
        b_val * a_val + (1.0 - a_val),
    )


def _contrast_ratio(fg_color, bg_color):
    """Return WCAG contrast ratio between foreground and background colors."""
    fg_rgb = _blend_on_white(to_rgba(fg_color))
    bg_rgb = _blend_on_white(to_rgba(bg_color))
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _infer_bg_color(txt, bg_regions, renderer):
    """Determine effective background color for a text artist."""
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None:
        fc = bbox_patch.get_facecolor()
        r_val, g_val, b_val, a_val = fc
        if a_val > 0.05:
            return (r_val, g_val, b_val, a_val)

    tb = txt.get_window_extent(renderer=renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    best_bg = WHITE
    best_z = -1e9
    for patch, color in bg_regions:
        pb = patch.get_window_extent(renderer=renderer)
        if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
            z = patch.get_zorder()
            if z >= best_z:
                best_z = z
                best_bg = color
    return best_bg


def check_and_save(fig, path_noext, bg_regions=None):
    """Automated layout, font, contrast, and frame gate; saves PNG and SVG."""
    if bg_regions is None:
        bg_regions = ()

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    errors = []
    seen = set()
    text_items = []

    def _collect(artist, parent_ax=None, is_annotation=False):
        if artist is None or id(artist) in seen:
            return
        seen.add(id(artist))
        if not artist.get_visible():
            return
        content = artist.get_text().strip()
        if not content:
            return
        text_items.append((artist, parent_ax, is_annotation))

    for t in fig.texts:
        _collect(t, None, False)

    for ax in fig.axes:
        _collect(ax.title, ax, False)
        _collect(ax.xaxis.label, ax, False)
        _collect(ax.yaxis.label, ax, False)
        if ax.axison:
            for tick_t in ax.get_xticklabels():
                _collect(tick_t, ax, False)
            for tick_t in ax.get_yticklabels():
                _collect(tick_t, ax, False)
        for t in ax.texts:
            _collect(t, ax, ax.axison)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for t in leg.get_texts():
                _collect(t, ax, False)

    checked_boxes = []
    for txt, parent_ax, is_annotation in text_items:
        content = txt.get_text().replace("\n", " | ")
        fsize = txt.get_fontsize()
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font < 6.0 pt ({fsize:.2f}): {content}")

        bg_col = _infer_bg_color(txt, bg_regions, renderer)
        cr = _contrast_ratio(txt.get_color(), bg_col)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5: {content}")

        tb = txt.get_window_extent(renderer=renderer)
        if tb.x0 < 2.0 or tb.y0 < 2.0 or tb.x1 > fig_w - 2.0 or tb.y1 > fig_h - 2.0:
            errors.append(
                f"Text outside figure margin ({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f} vs {fig_w}x{fig_h}): {content}"
            )

        if is_annotation and parent_ax is not None:
            ax_box = parent_ax.get_window_extent(renderer=renderer)
            cx = 0.5 * (tb.x0 + tb.x1)
            cy = 0.5 * (tb.y0 + tb.y1)
            if ax_box.x0 <= cx <= ax_box.x1 and ax_box.y0 <= cy <= ax_box.y1:
                if (
                    tb.x0 < ax_box.x0 + 1.0
                    or tb.y0 < ax_box.y0 + 1.0
                    or tb.x1 > ax_box.x1 - 1.0
                    or tb.y1 > ax_box.y1 - 1.0
                ):
                    errors.append(f"Annotation crosses data axes frame: {content}")

        checked_boxes.append((tb, content))

    n_boxes = len(checked_boxes)
    for i in range(n_boxes):
        b_i, c_i = checked_boxes[i]
        for j in range(i + 1, n_boxes):
            b_j, c_j = checked_boxes[j]
            ox = min(b_i.x1, b_j.x1) - max(b_i.x0, b_j.x0)
            oy = min(b_i.y1, b_j.y1) - max(b_i.y0, b_j.y0)
            if ox > 1.5 and oy > 1.5:
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): '{c_i}' vs '{c_j}'")

    if errors:
        raise RuntimeError("Figure gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure():
    """Construct Figure 46.1."""
    _ = np.random.default_rng(SEED)

    plt.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
        "font.size": 7.0,
        "axes.titlesize": 8.0,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.0,
        "ytick.labelsize": 7.0,
        "legend.fontsize": 6.5,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor=WHITE)
    bg_regions = []

    # Panel labels
    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)
    fig.text(0.506, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)

    # =========================================================================
    # PANEL (a) — Upper: Hamilton's rule phase plane (rb - c > 0)
    # =========================================================================
    ax_a = fig.add_axes((0.088, 0.435, 0.388, 0.450))
    r_grid = np.linspace(0.0, 1.0, 200)

    p_fav = ax_a.fill_between(r_grid, 0.0, r_grid, color=BLUE_BG, alpha=1.0, zorder=1)
    p_dis = ax_a.fill_between(r_grid, r_grid, 1.0, color=RED_BG, alpha=1.0, zorder=1)
    bg_regions.append((p_fav, BLUE_BG))
    bg_regions.append((p_dis, RED_BG))

    ax_a.plot(r_grid, r_grid, color=BLUE, lw=1.8, zorder=3)

    # Monogamy landmark at r = 0.5 (r_s = r_o = 0.5 in b r_s > r_o c)
    ax_a.plot((0.5, 0.5), (0.0, 0.5), color=GREEN_TXT, lw=0.9, ls="--", zorder=3)
    ax_a.plot((0.0, 0.5), (0.5, 0.5), color=GREEN_TXT, lw=0.9, ls="--", zorder=3)
    ax_a.scatter((0.5,), (0.5,), s=30, facecolor=GREEN, edgecolor=WHITE, linewidth=0.8, zorder=5)

    ax_a.text(
        0.24, 0.79, "Disfavoured\n(rb \u2212 c < 0)",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=RED_TXT, zorder=4,
    )
    ax_a.text(
        0.76, 0.16, "Altruism favoured\n(rb \u2212 c > 0)",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=BLUE_TXT, zorder=4,
    )
    ax_a.annotate(
        "Lifetime monogamy\n(r\u209b = r\u2092 = 0.5)",
        xy=(0.505, 0.495), xytext=(0.76, 0.43),
        fontsize=6.1, color=GREEN_TXT, fontweight="bold", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=GREEN_BG, edgecolor=GREEN, lw=0.7),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.85, shrinkA=2, shrinkB=4),
        zorder=6,
    )
    ax_a.text(
        0.24, 0.30, "rb \u2212 c = 0",
        rotation=32, ha="center", va="center", fontsize=6.3, fontweight="bold",
        color=BLUE_TXT, zorder=4,
    )

    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.set_xticks((0.0, 0.25, 0.5, 0.75, 1.0))
    ax_a.set_xticklabels(("0", "0.25", "0.5", "0.75", "1"))
    ax_a.set_yticks((0.0, 0.25, 0.5, 0.75, 1.0))
    ax_a.set_yticklabels(("0", "0.25", "0.5", "0.75", "1"))
    ax_a.set_xlabel("Genetic relatedness, r", labelpad=3)
    ax_a.set_ylabel("Cost-to-benefit ratio, c / b", labelpad=4)
    ax_a.set_title("Hamilton\u2019s rule (rb \u2212 c > 0)", fontweight="bold", pad=6, color=DARK_TXT)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.tick_params(width=0.5, length=3)

    # =========================================================================
    # PANEL (a) — Lower: Special vs General regression formulations
    # =========================================================================
    ax_a2 = fig.add_axes((0.018, 0.022, 0.470, 0.295))
    ax_a2.set_xlim(-0.25, 10.25)
    ax_a2.set_ylim(-0.25, 10.25)
    ax_a2.axis("off")

    ax_a2.text(
        5.0, 9.35, "Formulations of Hamilton\u2019s rule",
        ha="center", va="center", fontsize=7.0, fontweight="bold", color=DARK_TXT,
    )

    # Left card: Special version
    box_sp = FancyBboxPatch(
        (0.10, 0.45), 4.30, 7.75,
        boxstyle="round,pad=0.14,rounding_size=0.35",
        facecolor=BLUE_BG, edgecolor=BLUE, lw=0.85, zorder=1,
    )
    ax_a2.add_patch(box_sp)
    bg_regions.append((box_sp, BLUE_BG))

    ax_a2.text(
        2.25, 7.05, "Special version",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=BLUE_TXT, zorder=3,
    )
    ax_a2.text(
        2.25, 3.55,
        "Restrictive additive pay-offs\nFixed model parameters\nPitfall: raw pay-offs \u2260 b, c",
        ha="center", va="center", fontsize=6.1, color=DARK_TXT, linespacing=1.42, zorder=3,
    )

    # Right card: General version
    box_gen = FancyBboxPatch(
        (5.60, 0.45), 4.30, 7.75,
        boxstyle="round,pad=0.14,rounding_size=0.35",
        facecolor=GREEN_BG, edgecolor=GREEN, lw=0.85, zorder=1,
    )
    ax_a2.add_patch(box_gen)
    bg_regions.append((box_gen, GREEN_BG))

    ax_a2.text(
        7.75, 7.05, "General regression version",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=GREEN_TXT, zorder=3,
    )
    ax_a2.text(
        7.75, 3.55,
        "Nonadditive regression b, c\nExpected allelic fitness effects\nCausal meaning debated",
        ha="center", va="center", fontsize=6.1, color=DARK_TXT, linespacing=1.42, zorder=3,
    )

    # Center connector with clear shaft
    arr_fg = FancyArrowPatch(
        (4.62, 4.30), (5.38, 4.30),
        arrowstyle="<->", mutation_scale=6.2, color=GREY_TXT, lw=0.9, zorder=3,
    )
    ax_a2.add_patch(arr_fg)

    # =========================================================================
    # PANEL (b) — Kin selection vs multilevel selection in group-structured pops
    # =========================================================================
    ax_b = fig.add_axes((0.512, 0.022, 0.476, 0.910))
    ax_b.set_xlim(-0.15, 10.15)
    ax_b.set_ylim(-0.15, 10.15)
    ax_b.axis("off")

    ax_b.text(
        5.0, 9.75, "Kin selection vs multilevel selection (MLS)",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Top schematic: Group-structured population
    pop_outer = FancyBboxPatch(
        (0.15, 6.25), 9.70, 3.00,
        boxstyle="round,pad=0.10,rounding_size=0.30",
        facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.75, zorder=1,
    )
    ax_b.add_patch(pop_outer)
    bg_regions.append((pop_outer, GREY_BG))

    ax_b.text(
        5.0, 8.98, "Group-structured population",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # Group 1 (high cooperator frequency)
    g1_box = FancyBboxPatch(
        (0.50, 6.55), 4.15, 2.02,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=WHITE, edgecolor=GREEN, lw=0.85, zorder=2,
    )
    ax_b.add_patch(g1_box)
    bg_regions.append((g1_box, WHITE))

    ax_b.text(
        2.575, 8.30, "Group 1: high cooperation",
        ha="center", va="center", fontsize=6.2, fontweight="bold", color=GREEN_TXT, zorder=4,
    )
    g1_coords = ((1.08, 7.45), (1.83, 7.45), (2.58, 7.45), (3.33, 7.45), (4.08, 7.45))
    g1_cols = (BLUE, BLUE, BLUE, BLUE, ORANGE)
    for (cx, cy), col in zip(g1_coords, g1_cols):
        ax_b.add_patch(Circle((cx, cy), 0.22, facecolor=col, edgecolor=WHITE, lw=0.6, zorder=4))
    arr_help = FancyArrowPatch(
        (1.22, 7.72), (1.70, 7.72),
        connectionstyle="arc3,rad=-0.45", arrowstyle="-|>",
        mutation_scale=6.5, color=BLUE_TXT, lw=0.8, zorder=5,
    )
    ax_b.add_patch(arr_help)
    ax_b.text(
        2.575, 6.84, "Higher group output (\u2212c, +b)",
        ha="center", va="center", fontsize=6.0, color=GREY_TXT, zorder=4,
    )

    # Group 2 (low cooperator frequency)
    g2_box = FancyBboxPatch(
        (5.35, 6.55), 4.15, 2.02,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=WHITE, edgecolor=ORANGE, lw=0.85, zorder=2,
    )
    ax_b.add_patch(g2_box)
    bg_regions.append((g2_box, WHITE))

    ax_b.text(
        7.425, 8.30, "Group 2: low cooperation",
        ha="center", va="center", fontsize=6.2, fontweight="bold", color=ORANGE_TXT, zorder=4,
    )
    g2_coords = ((5.93, 7.45), (6.68, 7.45), (7.43, 7.45), (8.18, 7.45), (8.93, 7.45))
    g2_cols = (BLUE, ORANGE, ORANGE, ORANGE, ORANGE)
    for (cx, cy), col in zip(g2_coords, g2_cols):
        ax_b.add_patch(Circle((cx, cy), 0.22, facecolor=col, edgecolor=WHITE, lw=0.6, zorder=4))
    ax_b.text(
        7.425, 6.84, "Lower group output",
        ha="center", va="center", fontsize=6.0, color=GREY_TXT, zorder=4,
    )

    # Legend centered cleanly between the two downward arrows
    ax_b.add_patch(Circle((2.65, 5.82), 0.12, facecolor=BLUE, edgecolor=WHITE, lw=0.4, zorder=4))
    ax_b.text(2.88, 5.82, "Cooperator", ha="left", va="center", fontsize=6.05, color=DARK_TXT, zorder=4)
    ax_b.add_patch(Circle((5.15, 5.82), 0.12, facecolor=ORANGE, edgecolor=WHITE, lw=0.4, zorder=4))
    ax_b.text(5.38, 5.82, "Non-cooperator", ha="left", va="center", fontsize=6.05, color=DARK_TXT, zorder=4)

    # Downward arrows placed on outer flanks, completely clear of legend
    ax_b.add_patch(FancyArrowPatch(
        (1.35, 6.18), (1.35, 5.42),
        arrowstyle="-|>", mutation_scale=8.0, color=BLUE, lw=1.05, zorder=3,
    ))
    ax_b.add_patch(FancyArrowPatch(
        (8.65, 6.18), (8.65, 5.42),
        arrowstyle="-|>", mutation_scale=8.0, color=ORANGE_TXT, lw=1.05, zorder=3,
    ))

    # Middle Left card: Kin selection
    card_kin = FancyBboxPatch(
        (0.15, 1.98), 4.35, 3.35,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=BLUE_BG, edgecolor=BLUE, lw=0.85, zorder=1,
    )
    ax_b.add_patch(card_kin)
    bg_regions.append((card_kin, BLUE_BG))

    hdr_kin = FancyBboxPatch(
        (0.24, 4.66), 4.17, 0.58,
        boxstyle="round,pad=0.04,rounding_size=0.18",
        facecolor=BLUE, edgecolor=BLUE, lw=0.5, zorder=2,
    )
    ax_b.add_patch(hdr_kin)
    bg_regions.append((hdr_kin, BLUE))

    ax_b.text(
        2.325, 4.95, "Kin selection",
        ha="center", va="center", fontsize=6.7, fontweight="bold", color=WHITE, zorder=3,
    )
    ax_b.text(
        2.325, 3.28,
        "Inclusive & direct fitness\nDirect (\u2212c) + indirect (rb)\nFocus: optimal phenotypes\nPredicts intragroup conflict",
        ha="center", va="center", fontsize=6.05, color=DARK_TXT, linespacing=1.45, zorder=3,
    )

    # Middle Right card: Multilevel selection & contextual analysis
    card_mls = FancyBboxPatch(
        (5.50, 1.98), 4.35, 3.35,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.85, zorder=1,
    )
    ax_b.add_patch(card_mls)
    bg_regions.append((card_mls, ORANGE_BG))

    hdr_mls = FancyBboxPatch(
        (5.59, 4.66), 4.17, 0.58,
        boxstyle="round,pad=0.04,rounding_size=0.18",
        facecolor=ORANGE_TXT, edgecolor=ORANGE_TXT, lw=0.5, zorder=2,
    )
    ax_b.add_patch(hdr_mls)
    bg_regions.append((hdr_mls, ORANGE_TXT))

    ax_b.text(
        7.675, 4.95, "MLS & contextual analysis",
        ha="center", va="center", fontsize=6.7, fontweight="bold", color=WHITE, zorder=3,
    )
    ax_b.text(
        7.675, 3.28,
        "Group selection & contextual\nWithin- vs between-group\nFocus: ongoing selection\nClass structure limits cov.",
        ha="center", va="center", fontsize=6.05, color=DARK_TXT, linespacing=1.45, zorder=3,
    )

    # Clean bidirectional comparison arrow between cards with visible shaft
    ax_b.add_patch(FancyArrowPatch(
        (4.65, 3.55), (5.35, 3.55),
        arrowstyle="<->", mutation_scale=6.2, color=PURPLE, lw=1.0, zorder=4,
    ))

    # Bottom synthesis box
    syn_box = FancyBboxPatch(
        (0.15, 0.12), 9.70, 1.46,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=GREY_BG, edgecolor=PURPLE, lw=0.85, zorder=1,
    )
    ax_b.add_patch(syn_box)
    bg_regions.append((syn_box, GREY_BG))

    ax_b.text(
        5.0, 1.24, "Mathematical link & unresolved debate",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color=PURPLE, zorder=3,
    )
    ax_b.text(
        5.0, 0.58,
        "Direct-fitness kin selection and contextual MLS share one Price equation,\nbut equivalence requires extra assumptions; generality stays contested.",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.35, zorder=3,
    )

    return fig, bg_regions


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig, bg_regions = build_figure()
    out_stem = os.path.join(outdir, "fig46_1_hamiltons_rule_levels")
    check_and_save(fig, out_stem, bg_regions=bg_regions)


if __name__ == "__main__":
    main()