# FILE: fig45_4_eco_evolutionary_feedbacks.py
"""Figure 45.4: Eco-evolutionary feedbacks between rapid evolution and ecological dynamics.

Illustrative predator-prey phase curves and empirical/meta-analytic summary
drawn for the Genomics Theory Book from Chapter 45 concepts and cited
literature (refs. 76, 77, 81, 83, 84, 162); Panel a shows stylized curves,
not raw time-series measurements.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_DARK = "#15517C"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
PURPLE_DARK = "#3F3C73"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
INK = "#1A1A1A"

matplotlib.rcParams.update({
    "font.family": ["Liberation Sans", "DejaVu Sans"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Liberation Sans",
    "mathtext.it": "Liberation Sans:italic",
    "mathtext.bf": "Liberation Sans:bold",
    "font.size": 7.0,
    "axes.titlesize": 8.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
    "legend.fontsize": 6.4,
    "axes.linewidth": 0.5,
    "axes.grid": False,
    "svg.fonttype": "none",
    "savefig.dpi": 300,
})


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (a * r + (1.0 - a), a * g + (1.0 - a), a * b + (1.0 - a))


def _rel_luminance(rgb):
    r, g, b = rgb
    lin = []
    for c in (r, g, b):
        lin.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _containing_patch(text_obj, renderer):
    ax = text_obj.axes
    if ax is None:
        return None
    tb = text_obj.get_window_extent(renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    best_z = -1e9
    best_patch = None
    for patch in ax.patches:
        if not patch.get_visible():
            continue
        if isinstance(patch, mpatches.FancyArrowPatch):
            continue
        fc = patch.get_facecolor()
        if fc is None:
            continue
        r, g, b, a = mcolors.to_rgba(fc)
        if a <= 0.01:
            continue
        pb = patch.get_window_extent(renderer)
        if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
            z = patch.get_zorder()
            if z >= best_z:
                best_z = z
                best_patch = patch
    return best_patch


def _effective_bg_rgb(text_obj, renderer):
    bp = text_obj.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        if fc is not None:
            r, g, b, a = mcolors.to_rgba(fc)
            if a > 0.01:
                return _blend_over_white((r, g, b, a))

    patch = _containing_patch(text_obj, renderer)
    if patch is not None:
        r, g, b, a = mcolors.to_rgba(patch.get_facecolor())
        return _blend_over_white((r, g, b, a))

    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, card fit, frame clearance, and overlaps; save PNG & SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer)
    errors = []

    visible_texts = []
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible():
            continue
        txt = t.get_text().strip()
        if not txt:
            continue
        tb = t.get_window_extent(renderer)
        if tb.width <= 0.0 or tb.height <= 0.0:
            continue
        visible_texts.append((t, txt, tb))

        fs = t.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fs:.2f} pt): {txt!r}")

        fg_rgb = mcolors.to_rgb(t.get_color())
        bg_rgb = _effective_bg_rgb(t, renderer)
        ratio = _wcag_ratio(fg_rgb, bg_rgb)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {txt!r}")

        if (
            tb.x0 < fig_bbox.x0 + 2.0
            or tb.y0 < fig_bbox.y0 + 2.0
            or tb.x1 > fig_bbox.x1 - 2.0
            or tb.y1 > fig_bbox.y1 - 2.0
        ):
            errors.append(f"Text outside figure margin (2 px): {txt!r}")

        patch = _containing_patch(t, renderer)
        if patch is not None and isinstance(patch, mpatches.FancyBboxPatch):
            pb = patch.get_window_extent(renderer)
            if (
                tb.x0 < pb.x0 + 1.5
                or tb.x1 > pb.x1 - 1.5
                or tb.y0 < pb.y0 + 1.0
                or tb.y1 > pb.y1 - 1.0
            ):
                errors.append(f"Text overflows card bounds: {txt!r}")

    ax_boxes = [(ax, ax.get_window_extent(renderer)) for ax in fig.axes]

    for ax, ax_bbox in ax_boxes:
        if not ax.axison:
            continue
        for t in ax.texts:
            if not t.get_visible() or not t.get_text().strip():
                continue
            tb = t.get_window_extent(renderer)
            if (
                tb.x0 < ax_bbox.x0 - 0.5
                or tb.y0 < ax_bbox.y0 - 0.5
                or tb.x1 > ax_bbox.x1 + 0.5
                or tb.y1 > ax_bbox.y1 + 0.5
            ):
                errors.append(f"Annotation crosses data axes frame: {t.get_text().strip()!r}")

    for t, txt, tb in visible_texts:
        owner = t.axes
        if owner is None:
            continue
        for other_ax, other_bbox in ax_boxes:
            if other_ax is owner:
                continue
            ix0 = max(tb.x0, other_bbox.x0)
            iy0 = max(tb.y0, other_bbox.y0)
            ix1 = min(tb.x1, other_bbox.x1)
            iy1 = min(tb.y1, other_bbox.y1)
            if ix1 - ix0 > 1.0 and iy1 - iy0 > 1.0:
                errors.append(f"Text {txt!r} intrudes into another axes panel")

    n_txt = len(visible_texts)
    for i in range(n_txt):
        ti, txti, bi = visible_texts[i]
        for j in range(i + 1, n_txt):
            tj, txtj, bj = visible_texts[j]
            ix0 = max(bi.x0, bj.x0)
            iy0 = max(bi.y0, bj.y0)
            ix1 = min(bi.x1, bj.x1)
            iy1 = min(bi.y1, bj.y1)
            if ix1 - ix0 > 1.0 and iy1 - iy0 > 1.0:
                errors.append(f"Overlapping texts: {txti!r} vs {txtj!r}")

    if errors:
        raise RuntimeError("check_and_save gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_card(ax, x, y, w, h, fc, ec, lw=0.85, ls="-", radius=0.22, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def build_figure():
    _ = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="white")

    # Panel labels and main titles
    fig.text(0.012, 0.922, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.038, 0.926, "Predator-prey phase shift via rapid evolution", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    fig.text(0.510, 0.922, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.536, 0.926, "Field, mesocosm & meta-analytic ecological effects", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    # ------------------------------------------------------------------
    # Panel a: Two stacked illustrative predator-prey time series
    # ------------------------------------------------------------------
    ax_a1 = fig.add_axes((0.088, 0.555, 0.392, 0.275))
    ax_a2 = fig.add_axes((0.088, 0.135, 0.392, 0.305))

    fig.text(0.022, 0.495, "Relative density", fontsize=8.0, rotation=90.0, va="center", ha="center", color=INK)

    t = np.linspace(0.0, 24.0, 400)

    # Top trace: Single-clone algal culture (short period T1 = 6.0, classic quarter-period lag = 1.5)
    t_per1 = 6.0
    prey1 = 0.49 + 0.34 * np.sin(2.0 * np.pi * t / t_per1)
    pred1 = 0.47 + 0.32 * np.sin(2.0 * np.pi * (t - 0.25 * t_per1) / t_per1)

    ax_a1.plot(t, prey1, color=GREEN, lw=1.65, label="Algae (prey)", zorder=3)
    ax_a1.plot(t, pred1, color=RED, lw=1.55, ls="--", label="Rotifer (predator)", zorder=4)
    ax_a1.set_xlim(0.0, 24.0)
    ax_a1.set_ylim(0.0, 1.30)
    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)
    ax_a1.set_xticks((0.0, 6.0, 12.0, 18.0, 24.0))
    ax_a1.set_xticklabels(("", "", "", "", ""))
    ax_a1.set_yticks((0.2, 0.85))
    ax_a1.set_yticklabels(("Low", "High"))
    ax_a1.set_title("Single-clone algae (ecological dynamics only)", fontsize=7.0, fontweight="bold", loc="left", pad=4.0, color=GREY_DARK)

    # Highlight 1/4-period phase lag between prey peak (t=7.5) and predator peak (t=9.0)
    p1_prey = 7.5
    p1_pred = 9.0
    ax_a1.axvline(p1_prey, ymin=0.64, ymax=0.78, color=GREEN, lw=0.75, ls=":", zorder=2)
    ax_a1.axvline(p1_pred, ymin=0.62, ymax=0.78, color=RED, lw=0.75, ls=":", zorder=2)
    ax_a1.annotate(
        "",
        xy=(p1_pred, 0.99),
        xytext=(p1_prey, 0.99),
        arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=0.8, mutation_scale=6.0),
        zorder=5,
    )
    ax_a1.text(7.80, 1.07, "1/4-period lag", fontsize=6.15, fontweight="bold", color=INK, ha="center", va="bottom", zorder=6)

    # Compact legend in top right of ax_a1
    ax_a1.legend(
        loc="upper right",
        frameon=True,
        facecolor="white",
        edgecolor=GREY_BAND,
        framealpha=0.92,
        borderpad=0.32,
        handlelength=1.7,
        fontsize=6.15,
    )

    # Bottom trace: Genetically variable algae (longer period T2 = 12.0, nearly out-of-phase ~0.46*T2 lag)
    t_per2 = 12.0
    prey2 = 0.56 + 0.31 * np.sin(2.0 * np.pi * t / t_per2)
    pred2 = 0.54 + 0.30 * np.sin(2.0 * np.pi * (t - 0.46 * t_per2) / t_per2)

    ax_a2.plot(t, prey2, color=GREEN, lw=1.65, zorder=3)
    ax_a2.plot(t, pred2, color=RED, lw=1.55, ls="--", zorder=4)
    ax_a2.set_xlim(0.0, 24.0)
    ax_a2.set_ylim(-0.72, 1.32)
    ax_a2.spines["top"].set_visible(False)
    ax_a2.spines["right"].set_visible(False)
    ax_a2.set_xticks((0.0, 6.0, 12.0, 18.0, 24.0))
    ax_a2.set_xticklabels(("0", "6", "12", "18", "24"))
    ax_a2.set_yticks((0.25, 0.88))
    ax_a2.set_yticklabels(("Low", "High"))
    ax_a2.set_xlabel("Time (illustrative units)", labelpad=4.0)
    ax_a2.set_title("Genetically variable algae (defence-competition)", fontsize=7.0, fontweight="bold", loc="left", pad=4.0, color=BLUE_DARK)

    # Highlight nearly out-of-phase lag (~1/2 period) between prey peak (t=3.0) and predator peak (t=8.52)
    p2_prey = 3.0
    p2_pred = 8.52
    ax_a2.axvline(p2_prey, ymin=0.71, ymax=0.80, color=GREEN, lw=0.75, ls=":", zorder=2)
    ax_a2.axvline(p2_pred, ymin=0.70, ymax=0.80, color=RED, lw=0.75, ls=":", zorder=2)
    ax_a2.annotate(
        "",
        xy=(p2_pred, 1.00),
        xytext=(p2_prey, 1.00),
        arrowprops=dict(arrowstyle="<|-|>", color=BLUE_DARK, lw=0.85, mutation_scale=6.0),
        zorder=5,
    )
    ax_a2.text(9.80, 1.06, "Nearly out-of-phase (longer cycle)", fontsize=6.1, fontweight="bold", color=BLUE_DARK, ha="center", va="bottom", zorder=6)

    # Grounded empirical summary pill inside bottom-right of ax_a2
    ax_a2.text(
        0.4, -0.285,
        "~1/2 of 21 consumer-resource series\n(1934-1997) show antiphase cycles",
        fontsize=6.05,
        color=INK,
        ha="left",
        va="bottom",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.65),
        zorder=6,
    )

    # ------------------------------------------------------------------
    # Panel b (top): Wild Myzus persicae two-clone rapid-evolution gains
    # ------------------------------------------------------------------
    ax_b1 = fig.add_axes((0.635, 0.610, 0.342, 0.220))
    ax_b1.set_title(r"Wild $\it{Myzus\ persicae}$ (two-clone vs single-clone)", fontsize=7.0, fontweight="bold", loc="left", pad=5.0, color=INK)
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)

    y_pos = (0.0, 1.0)
    gains = (42.0, 67.0)
    bar_colors = (BLUE, GREEN)
    ax_b1.barh(y_pos, gains, height=0.52, color=bar_colors, edgecolor="none", zorder=3)
    ax_b1.axvline(0.0, color=INK, lw=0.6, zorder=4)
    ax_b1.set_xlim(0.0, 95.0)
    ax_b1.set_ylim(-0.55, 1.55)
    ax_b1.set_yticks(y_pos)
    ax_b1.set_yticklabels(("Growth rate", "Max density"))
    ax_b1.set_xticks((0.0, 20.0, 40.0, 60.0, 80.0))
    ax_b1.set_xticklabels(("0%", "+20%", "+40%", "+60%", "+80%"))
    ax_b1.set_xlabel("Maximum gain over single-clone control", fontsize=7.0, labelpad=3.0)

    ax_b1.text(44.0, 0.0, "up to +42%", fontsize=6.3, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=5)
    ax_b1.text(69.0, 1.0, "up to +67%", fontsize=6.3, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=5)

    # ------------------------------------------------------------------
    # Panel b (bottom): Mesocosm shifts & 2017 meta-analysis cards
    # ------------------------------------------------------------------
    ax_b2 = fig.add_axes((0.512, 0.038, 0.476, 0.458))
    ax_b2.set_xlim(0.0, 10.0)
    ax_b2.set_ylim(0.0, 10.0)
    ax_b2.axis("off")

    # Top-left card: Trinidadian guppies
    _draw_card(ax_b2, 0.06, 5.18, 4.80, 4.64, BLUE_BG, BLUE, lw=0.9)
    ax_b2.text(2.46, 9.02, "Trinidadian guppies", fontsize=6.45, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_b2.text(2.46, 8.15, r"($\it{Poecilia\ reticulata}$, 2 origins)", fontsize=6.05, color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_b2.text(
        2.46, 6.48,
        "Local adaptation diverged\nalgal & detrital stocks, leaf\ndecomposition & nutrient flux",
        fontsize=6.05, color=INK, ha="center", va="center", zorder=5,
    )

    # Top-right card: Daphnia magna
    _draw_card(ax_b2, 5.14, 5.18, 4.80, 4.64, GREEN_BG, GREEN, lw=0.9)
    ax_b2.text(7.54, 9.02, r"$\it{Daphnia\ magna}$", fontsize=6.45, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_b2.text(7.54, 8.15, "(2-month local adaptation)", fontsize=6.05, color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_b2.text(
        7.54, 6.48,
        "Altered zooplankton community\nwith effect size similar to\nadding fish or macrophytes",
        fontsize=6.05, color=INK, ha="center", va="center", zorder=5,
    )

    # Bottom wide card: Meta-analysis (intraspecific vs species-level effects)
    _draw_card(ax_b2, 0.06, 0.14, 9.88, 4.48, ORANGE_BG, ORANGE, lw=0.9)
    ax_b2.text(
        5.0, 3.98,
        "Meta-analysis: intraspecific vs species-level effects",
        fontsize=6.35, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5,
    )

    # Two nested contrast sub-cards inside the meta-analysis box
    _draw_card(ax_b2, 0.30, 0.48, 4.48, 2.82, GREY_BG, GREY_BAND, lw=0.75, radius=0.18, zorder=3)
    ax_b2.text(2.54, 2.68, "Direct responses", fontsize=6.25, fontweight="bold", color=INK, ha="center", va="center", zorder=5)
    ax_b2.text(2.54, 1.94, "(e.g., consumption)", fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=5)
    ax_b2.text(2.54, 1.04, "Species > Intraspecific", fontsize=6.15, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=5)

    _draw_card(ax_b2, 5.22, 0.48, 4.48, 2.82, GREEN_BG, GREEN, lw=0.75, radius=0.18, zorder=3)
    ax_b2.text(7.46, 2.68, "Indirect responses", fontsize=6.25, fontweight="bold", color=INK, ha="center", va="center", zorder=5)
    ax_b2.text(7.46, 1.94, "(cascades & community)", fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=5)
    ax_b2.text(7.46, 1.04, "Intraspecific ≥ Species", fontsize=6.15, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig45_4_eco_evolutionary_feedbacks")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()