# FILE: fig61_3_protein_structure_scale.py
"""
Chapter 61, Figure 61.3: Protein structure prediction from the human proteome
to the known protein universe.

Illustrative summary diagram drawn from Chapter 61 cited values
(refs 6, 52, 69, 70, 71, 73, 74, 75, 76, 77, 78, 79), not raw empirical data.

Panel (a): Human proteome structural coverage compiled from cited values:
17% of residues covered experimentally vs 58% confidently predicted by
AlphaFold 2 (36% very high confidence; 98.5% of proteins covered), alongside
an independent assessment reporting structural coverage rising from a 48%
baseline to 76% and the dark proteome falling from 26% to 10%.
Panel (b): Log-scale expansion of predicted structure databases from initial
AlphaFold DB (>360,000 models across 21 model organisms) to expanded AlphaFold
DB (>214 million structures; 2.30 million Foldseek non-singleton clusters,
31% unannotated) and ESM Metagenomic Atlas (>617 million structures; >225
million high confidence), plus architectural progression from AlphaFold
(CASP14) to RoseTTAFold and AlphaFold 3.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors
from matplotlib.text import Text

SEED = 20261126
MM = 1.0 / 25.4

# Exact STYLE_SPEC palette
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
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLACK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"

plt.rcParams.update({
    "font.family": ["Liberation Sans", "DejaVu Sans"],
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


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)
    channels = []
    for c in (r, g, b):
        if c <= 0.03928:
            channels.append(c / 12.92)
        else:
            channels.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = channels
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (r * a + (1.0 - a), g * a + (1.0 - a), b * a + (1.0 - a))


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _effective_bg_for_text(txt, renderer):
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None and bbox_patch.get_visible():
        fc = bbox_patch.get_facecolor()
        r, g, b, a = fc
        if a > 0.01:
            return _blend_over_white((r, g, b, a))

    ax = txt.axes
    if ax is not None:
        tb = txt.get_window_extent(renderer=renderer)
        cx = 0.5 * (tb.x0 + tb.x1)
        cy = 0.5 * (tb.y0 + tb.y1)
        best_z = -1e9
        best_bg = (1.0, 1.0, 1.0)
        for patch in ax.patches:
            if not patch.get_visible():
                continue
            fc = patch.get_facecolor()
            r, g, b, a = fc
            if a <= 0.01:
                continue
            if patch.get_zorder() >= txt.get_zorder():
                continue
            pb = patch.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                if patch.get_zorder() >= best_z:
                    best_z = patch.get_zorder()
                    best_bg = _blend_over_white((r, g, b, a))
        return best_bg
    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Automated layout, font, WCAG contrast, bounds, frame, and overlap gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    errors = []
    visible_texts = []

    for txt in fig.findobj(match=Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        # 2. WCAG contrast ratio check (>= 4.5:1)
        fg = txt.get_color()
        bg = _effective_bg_for_text(txt, renderer)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(f"Low WCAG contrast {cr:.2f} (<4.5) for {content!r} fg={fg} bg={bg}")

        # 3. Inside figure bounds with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        margin = 2.0
        if tb.x0 < margin or tb.y0 < margin or tb.x1 > fig_w - margin or tb.y1 > fig_h - margin:
            errors.append(
                f"Text out of bounds ({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                f"vs ({fig_w},{fig_h}): {content!r}"
            )

        # 4. Data-axes annotation must not cross axes frame
        ax = txt.axes
        if ax is not None and ax.axison and txt in ax.texts:
            ab = ax.get_window_extent(renderer=renderer)
            if tb.x0 < ab.x0 - 0.5 or tb.x1 > ab.x1 + 0.5 or tb.y0 < ab.y0 - 0.5 or tb.y1 > ab.y1 + 0.5:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        visible_texts.append((content, tb))

    # 5. Pairwise text bounding-box overlap check
    n_txt = len(visible_texts)
    for i in range(n_txt):
        c1, b1 = visible_texts[i]
        for j in range(i + 1, n_txt):
            c2, b2 = visible_texts[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {c1!r} vs {c2!r}"
                )

    if errors:
        raise RuntimeError("Figure gate failed:\n  - " + "\n  - ".join(errors))

    outdir = os.path.dirname(path_noext)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _add_box(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", r=1.6, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.35,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def build_figure(outdir):
    _ = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.930, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.036, 0.933, "Human proteome structural coverage",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    fig.text(0.515, 0.930, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.539, 0.933, "Predicted structure databases & model scope",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    # =========================================================================
    # PANEL (a): Human proteome structural coverage (exact cited percentages)
    # =========================================================================
    ax_a = fig.add_axes((0.155, 0.165, 0.335, 0.725))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    # Bar vertical coordinates (bottom to top)
    y_dark_af = 0.7
    y_dark_base = 1.65
    y_cov_af = 3.05
    y_cov_base = 4.00
    y_res_af = 5.55
    y_res_exp = 6.50
    bar_h = 0.68

    # Subtle separator lines between metric groups
    ax_a.axhline(4.80, color=GREY_BAND, lw=0.55, ls=":", zorder=1)
    ax_a.axhline(2.35, color=GREY_BAND, lw=0.55, ls=":", zorder=1)

    # Group 1: Residue-level coverage (AlphaFold 2 human proteome study)
    ax_a.barh(y_res_exp, 17.0, height=bar_h, color=GREY_BAND, edgecolor=GREY_DARK, lw=0.6, zorder=3)
    ax_a.text(19.5, y_res_exp, "17%", fontsize=6.4, fontweight="bold", color=GREY_DARK, va="center", ha="left")

    # 58% AlphaFold 2 confident (subdivided at 36% very high confidence)
    ax_a.barh(y_res_af, 36.0, height=bar_h, color=BLUE, edgecolor=BLUE, lw=0.6, zorder=3)
    ax_a.barh(y_res_af, 22.0, left=36.0, height=bar_h, color=BLUE_BG, edgecolor=BLUE, lw=0.75, zorder=3)
    ax_a.text(18.0, y_res_af, "36% v. high", fontsize=6.0, fontweight="bold",
              color="white", va="center", ha="center", zorder=4)
    ax_a.text(60.5, y_res_af, "58% total", fontsize=6.4, fontweight="bold",
              color=BLUE_TXT, va="center", ha="left")

    # Group 2: Independent structural coverage (48% baseline -> 76% with AF2)
    ax_a.barh(y_cov_base, 48.0, height=bar_h, color=GREY_BAND, edgecolor=GREY_DARK, lw=0.6, zorder=3)
    ax_a.text(50.5, y_cov_base, "48%", fontsize=6.4, fontweight="bold", color=GREY_DARK, va="center", ha="left")

    ax_a.barh(y_cov_af, 76.0, height=bar_h, color=GREEN, edgecolor=GREEN_TXT, lw=0.6, zorder=3)
    ax_a.text(78.5, y_cov_af, "76%", fontsize=6.4, fontweight="bold", color=GREEN_TXT, va="center", ha="left")

    # Group 3: Independent dark proteome (26% baseline -> 10% with AF2)
    ax_a.barh(y_dark_base, 26.0, height=bar_h, color=RED_BG, edgecolor=RED, lw=0.8, zorder=3)
    ax_a.text(28.5, y_dark_base, "26%", fontsize=6.4, fontweight="bold", color=RED_TXT, va="center", ha="left")

    ax_a.barh(y_dark_af, 10.0, height=bar_h, color=ORANGE, edgecolor=ORANGE_TXT, lw=0.6, zorder=3)
    ax_a.text(12.5, y_dark_af, "10%  (\u2193 dark proteome)", fontsize=6.2, fontweight="bold",
              color=ORANGE_TXT, va="center", ha="left")

    # Callout badge in open top-right area for 98.5% protein-level coverage
    ax_a.text(
        98.0, 6.85, "AF2 covers 98.5%\nof human proteins",
        fontsize=6.1, fontweight="bold", color=BLUE_TXT, ha="right", va="center",
        linespacing=1.18,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=BLUE_BG, edgecolor=BLUE, lw=0.75),
        zorder=5,
    )

    ax_a.set_xlim(0.0, 102.0)
    ax_a.set_ylim(0.0, 7.65)
    ax_a.set_xticks((0, 25, 50, 75, 100))
    ax_a.set_xticklabels(("0%", "25%", "50%", "75%", "100%"), fontsize=6.6)
    ax_a.set_xlabel("Share of human proteome / residues (%)", fontsize=7.0, color=BLACK, labelpad=3.0)

    y_ticks = (y_dark_af, y_dark_base, y_cov_af, y_cov_base, y_res_af, y_res_exp)
    y_labels = (
        "Dark (+AF2)",
        "Dark (baseline)",
        "Coverage (+AF2)",
        "Coverage (base)",
        "AF2 confident",
        "Experimental",
    )
    ax_a.set_yticks(y_ticks)
    ax_a.set_yticklabels(y_labels, fontsize=6.5, color=BLACK)

    fig.text(0.036, 0.022, "Top: residue coverage (AF2 vs exp.). Middle & bottom: independent study.",
             fontsize=6.0, style="italic", color=GREY_DARK, ha="left", va="bottom")

    # =========================================================================
    # PANEL (b) TOP: Log-scale predicted structure databases
    # =========================================================================
    ax_b1 = fig.add_axes((0.635, 0.455, 0.348, 0.435))
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)
    ax_b1.set_xscale("log")

    yb_init = 0.65
    yb_exp = 1.65
    yb_esm = 2.65
    bh_b = 0.62

    # 1. Initial AlphaFold DB (>360,000 models, 21 model organisms)
    ax_b1.barh(yb_init, 3.6e5, height=bh_b, color=GREY_BAND, edgecolor=GREY_DARK, lw=0.65, zorder=3)
    ax_b1.text(5.2e5, yb_init, ">360k (21 model orgs)", fontsize=6.1, fontweight="bold",
               color=GREY_DARK, va="center", ha="left")

    # 2. Expanded AlphaFold DB (>214 million predicted structures)
    ax_b1.barh(yb_exp, 2.14e8, height=bh_b, color=BLUE, edgecolor=BLUE_TXT, lw=0.65, zorder=3)
    ax_b1.text(3.2e8, yb_exp, ">214M", fontsize=6.4, fontweight="bold",
               color=BLUE_TXT, va="center", ha="left")

    # 3. ESM Metagenomic Atlas (>617 million structures; >225 million high confidence)
    ax_b1.barh(yb_esm, 6.17e8, height=bh_b, color=GREEN_BG, edgecolor=GREEN, lw=0.85, zorder=3)
    ax_b1.barh(yb_esm, 2.25e8, height=bh_b, color=GREEN_TXT, edgecolor=GREEN_TXT, lw=0.6, zorder=4)
    ax_b1.text(9.0e8, yb_esm, ">617M", fontsize=6.4, fontweight="bold",
               color=GREEN_TXT, va="center", ha="left")
    ax_b1.text(1.4e5, yb_esm, ">225M high conf.", fontsize=6.0, fontweight="bold",
               color="white", va="center", ha="left", zorder=5)

    # Foldseek clustering callout linked subtly from expanded AlphaFold DB bar
    ax_b1.annotate(
        "", xy=(2.14e8, 0.42), xytext=(2.14e8, 1.32),
        arrowprops=dict(arrowstyle="-|>,head_length=0.25,head_width=0.14",
                        color=BLUE, lw=0.8, ls="--", shrinkA=0.0, shrinkB=0.0),
        zorder=4,
    )
    ax_b1.text(
        2.14e8, 0.08, "Foldseek: 2.30M clusters\n(31% unannotated)",
        fontsize=6.0, color=BLUE_TXT, ha="center", va="center", linespacing=1.12,
        bbox=dict(boxstyle="round,pad=0.24", facecolor=BLUE_BG, edgecolor=BLUE, lw=0.65),
        zorder=5,
    )

    ax_b1.set_xlim(1.0e5, 9.5e9)
    ax_b1.set_ylim(-0.38, 3.25)
    ax_b1.set_xticks((1.0e5, 1.0e6, 1.0e7, 1.0e8, 1.0e9))
    ax_b1.set_xticklabels((r"$10^5$", r"$10^6$", r"$10^7$", r"$10^8$", r"$10^9$"), fontsize=6.4)
    ax_b1.minorticks_off()
    ax_b1.set_xlabel("Predicted structures (log scale)", fontsize=6.8, color=BLACK, labelpad=2.5)
    ax_b1.set_yticks((yb_init, yb_exp, yb_esm))
    ax_b1.set_yticklabels((
        "AlphaFold DB\n(initial)",
        "AlphaFold DB\n(expanded)",
        "ESM Atlas\n(15B LM)",
    ), fontsize=6.4, color=BLACK)

    # =========================================================================
    # PANEL (b) BOTTOM: Architectural progression strip
    # =========================================================================
    ax_b2 = fig.add_axes((0.514, 0.038, 0.474, 0.295))
    ax_b2.set_xlim(0.0, 100.0)
    ax_b2.set_ylim(0.0, 100.0)
    ax_b2.axis("off")

    ax_b2.text(1.0, 90.5, "Modelling scope progression (CASP14 to joint complexes)",
               fontsize=6.6, fontweight="bold", color=BLACK, ha="left", va="center")

    box_specs = (
        (1.0, 29.0, BLUE_BG, BLUE, BLUE_TXT, "AlphaFold", "CASP14 atomic\nsingle proteins"),
        (34.5, 29.0, GREEN_BG, GREEN, GREEN_TXT, "RoseTTAFold", "3-track network;\nprotein complexes"),
        (68.0, 31.0, ORANGE_BG, ORANGE, ORANGE_TXT, "AlphaFold 3", "Diffusion; proteins,\nDNA/RNA, ligands, ions"),
    )
    for bx, bw, fc, ec, tc, title, desc in box_specs:
        _add_box(ax_b2, bx, 14.0, bw, 63.0, fc, ec, lw=0.95, r=2.0, zorder=2)
        ax_b2.text(bx + 0.5 * bw, 62.0, title, fontsize=6.5, fontweight="bold",
                   color=tc, ha="center", va="center", zorder=4)
        ax_b2.text(bx + 0.5 * bw, 34.0, desc, fontsize=6.0, color=BLACK,
                   ha="center", va="center", linespacing=1.22, zorder=4)

    for x_a0, x_a1 in ((30.7, 33.9), (64.2, 67.4)):
        ax_b2.annotate(
            "", xy=(x_a1, 45.5), xytext=(x_a0, 45.5),
            arrowprops=dict(arrowstyle="-|>,head_length=0.28,head_width=0.17",
                            color=GREY_DARK, lw=1.0, shrinkA=0.0, shrinkB=0.0),
            zorder=5,
        )

    out_path = os.path.join(outdir, "fig61_3_protein_structure_scale")
    check_and_save(fig, out_path)


if __name__ == "__main__":
    idx_arg = 1
    out_dir = sys.argv[idx_arg] if len(sys.argv) > 1 else "."
    os.makedirs(out_dir, exist_ok=True)
    build_figure(out_dir)