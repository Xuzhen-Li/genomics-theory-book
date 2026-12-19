# FILE: fig49_1_morphogen_reaction_diffusion.py
"""Figure 49.1: Morphogen gradients and reaction-diffusion patterning.

Illustrative schematic and theoretical curves drawn from Chapter 49 concepts
and cited literature (Refs. 11, 20, 25, 30, 36, 59, 83); not raw empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

# House palette (STYLE_SPEC_batch8_v2)
BLUE = "#1F72AE"
BLUE_DARK = "#155A8A"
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
DARK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#ECEBF5"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)

    def _lin(ch):
        return ch / 12.92 if ch <= 0.03928 else ((ch + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated layout, typography, WCAG contrast, bounds, and frame gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.get_size_inches()
    dpi = fig.dpi
    max_x = fig_w * dpi
    max_y = fig_h * dpi
    margin_px = 2.0

    errors = []
    all_texts = fig.findobj(matplotlib.text.Text)
    visible_boxes = []

    for txt in all_texts:
        raw = txt.get_text()
        if not raw or not raw.strip() or not txt.get_visible():
            continue
        alpha = txt.get_alpha()
        if alpha is not None and alpha == 0:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt: {raw!r}")

        # 2. WCAG contrast >= 4.5:1 against white (or opaque bbox facecolor)
        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r, g, b, a = mcolors.to_rgba(fc)
            if a >= 0.9:
                bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(
                f"WCAG contrast {cr:.2f} < 4.5 for {raw!r} (fg={fg}, bg={bg})"
            )

        # 3. Text bounding box inside figure with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        if tb.width <= 0 or tb.height <= 0:
            continue
        if (
            tb.x0 < margin_px
            or tb.y0 < margin_px
            or tb.x1 > max_x - margin_px
            or tb.y1 > max_y - margin_px
        ):
            errors.append(
                f"Text out of figure bounds ({tb.x0:.1f},{tb.y0:.1f},"
                f"{tb.x1:.1f},{tb.y1:.1f} vs {max_x:.1f}x{max_y:.1f}): {raw!r}"
            )
        visible_boxes.append((raw, tb))

    # 4. Pairwise text-overlap check (zero text collisions)
    n_boxes = len(visible_boxes)
    for i in range(n_boxes):
        raw_i, bi = visible_boxes[i]
        for j in range(i + 1, n_boxes):
            raw_j, bj = visible_boxes[j]
            ox = min(bi.x1, bj.x1) - max(bi.x0, bj.x0)
            oy = min(bi.y1, bj.y1) - max(bi.y0, bj.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(f"Text overlap between {raw_i!r} and {raw_j!r}")

    # 5. Annotations inside data axes must not cross the axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ax_bb = ax.get_window_extent(renderer=renderer)
        for txt in ax.texts:
            raw = txt.get_text()
            if not raw or not raw.strip() or not txt.get_visible():
                continue
            tb = txt.get_window_extent(renderer=renderer)
            if (
                tb.x0 < ax_bb.x0 - 0.5
                or tb.y0 < ax_bb.y0 - 0.5
                or tb.x1 > ax_bb.x1 + 0.5
                or tb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Annotation crosses data axes frame: {raw!r}"
                )

    if errors:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def build_figure():
    plt.rcParams.update({
        "font.family": ["Liberation Sans", "DejaVu Sans"],
        "mathtext.fontset": "custom",
        "mathtext.rm": "Liberation Sans",
        "mathtext.it": "Liberation Sans:italic",
        "mathtext.bf": "Liberation Sans:bold",
        "font.size": 7.0,
        "axes.titlesize": 8.0,
        "axes.labelsize": 7.5,
        "xtick.labelsize": 6.8,
        "ytick.labelsize": 6.8,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig_w_mm = 160.0
    fig_h_mm = 86.0
    fig = plt.figure(figsize=(fig_w_mm * MM, fig_h_mm * MM), facecolor="#FFFFFF")

    # Panel labels & titles
    fig.text(
        0.012, 0.930, "a", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.038, 0.932,
        r"Morphogen gradient & readout ($\mathit{Drosophila}$ Bicoid)",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.512, 0.930, "b", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.538, 0.932,
        "Turing reaction–diffusion networks & wave",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )

    # ------------------------------------------------------------------
    # PANEL (a): Shared-x Bicoid gradient (top), sharp target genes (mid),
    # and readout modifiers strip (bottom)
    # ------------------------------------------------------------------
    x = np.linspace(0.0, 1.0, 260)
    y_bcd = np.exp(-x / 0.30)
    b1 = 0.29
    b2 = 0.61

    ax_a1 = fig.add_axes((0.086, 0.585, 0.376, 0.295))
    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)

    ax_a1.axvspan(0.0, b1, color=BLUE_BG, alpha=0.45, zorder=0)
    ax_a1.axvspan(b1, b2, color=GREEN_BG, alpha=0.65, zorder=0)
    ax_a1.axvspan(b2, 1.0, color=GREY_LIGHT, alpha=0.55, zorder=0)
    # Truncated at y = 0.90 so the guides stop below the horizontal arrow
    # (y = 0.98) and the "Protein age gradient (SDD)" label above it.
    ax_a1.plot((b1, b1), (0.0, 0.90), color=GREY_BAND, lw=0.7, ls="--", zorder=1)
    ax_a1.plot((b2, b2), (0.0, 0.90), color=GREY_BAND, lw=0.7, ls="--", zorder=1)

    ax_a1.fill_between(x, 0.0, y_bcd, color=BLUE, alpha=0.14, zorder=2)
    ax_a1.plot(x, y_bcd, color=BLUE, lw=1.8, zorder=3)
    ax_a1.plot((0.0, 0.0), (0.0, 1.0), color=BLUE_DARK, lw=2.6, zorder=4)

    ax_a1.annotate(
        "",
        xy=(0.86, 0.98),
        xytext=(0.18, 0.98),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.8),
        zorder=4,
    )
    ax_a1.text(
        0.52, 1.03,
        "Protein age gradient (SDD) " + _cite(59),
        fontsize=6.1, color=BLUE_DARK, ha="center", va="bottom",
    )
    ax_a1.text(
        0.37, 0.62,
        "Exponential Bicoid\ngradient " + _cite(11),
        fontsize=6.25, color=BLUE_DARK, ha="left", va="center",
    )
    ax_a1.annotate(
        "",
        xy=(0.20, float(np.exp(-0.20 / 0.30))),
        xytext=(0.35, 0.62),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.75),
        zorder=4,
    )

    ax_a1.set_xlim((0.0, 1.0))
    ax_a1.set_ylim((0.0, 1.24))
    ax_a1.set_yticks((0.0, 0.5, 1.0))
    ax_a1.set_xticks((0.0, 0.5, 1.0))
    ax_a1.set_xticklabels(("", "", ""))
    ax_a1.set_ylabel("Bicoid level", fontsize=7.3, color=DARK, labelpad=3)

    # Middle axes: sharp target-gene domains aligned to same A-P axis
    ax_a2 = fig.add_axes((0.086, 0.355, 0.376, 0.195))
    ax_a2.spines["top"].set_visible(False)
    ax_a2.spines["right"].set_visible(False)

    s_ant = 1.0 / (1.0 + np.exp((x - b1) / 0.014))
    s_mid = (
        1.0 / (1.0 + np.exp(-(x - b1) / 0.014))
        - 1.0 / (1.0 + np.exp(-(x - b2) / 0.014))
    )
    s_post = 1.0 / (1.0 + np.exp(-(x - b2) / 0.014))

    ax_a2.fill_between(x, 0.0, 0.84 * s_ant, color=ORANGE_BG, alpha=0.95, zorder=1)
    ax_a2.plot(x, 0.84 * s_ant, color=ORANGE, lw=1.4, zorder=2)

    ax_a2.fill_between(x, 0.0, 0.84 * s_mid, color=GREEN_BG, alpha=0.95, zorder=1)
    ax_a2.plot(x, 0.84 * s_mid, color=GREEN, lw=1.4, zorder=2)

    ax_a2.fill_between(x, 0.0, 0.84 * s_post, color=PURPLE_BG, alpha=0.95, zorder=1)
    ax_a2.plot(x, 0.84 * s_post, color=PURPLE, lw=1.4, zorder=2)

    ax_a2.axvline(b1, color=GREY_BAND, lw=0.7, ls="--", zorder=3)
    ax_a2.axvline(b2, color=GREY_BAND, lw=0.7, ls="--", zorder=3)

    ax_a2.text(
        0.145, 0.41, "Anterior\ntarget", fontsize=6.1, fontweight="bold",
        color=ORANGE_TXT, ha="center", va="center", zorder=4,
    )
    ax_a2.text(
        0.45, 0.41, "Mid\ntarget", fontsize=6.1, fontweight="bold",
        color=GREEN_TXT, ha="center", va="center", zorder=4,
    )
    ax_a2.text(
        0.805, 0.41, "Posterior\ntarget", fontsize=6.1, fontweight="bold",
        color=PURPLE, ha="center", va="center", zorder=4,
    )

    ax_a2.set_xlim((0.0, 1.0))
    ax_a2.set_ylim((0.0, 1.05))
    ax_a2.set_yticks((0.0, 1.0))
    ax_a2.set_yticklabels(("0.0", "1.0"))
    ax_a2.set_xticks((0.0, 0.5, 1.0))
    ax_a2.set_xticklabels(("0 (Ant.)", "0.5", "1.0 (Post.)"))
    ax_a2.set_ylabel("Target", fontsize=7.3, color=DARK, labelpad=3)
    ax_a2.set_xlabel("Anterior–posterior position", fontsize=7.3, color=DARK, labelpad=2.5)

    # Bottom schematic strip: readout shaped beyond static thresholds
    ax_a3 = fig.add_axes((0.014, 0.022, 0.468, 0.205))
    ax_a3.axis("off")
    ax_a3.set_xlim((-0.015, 1.015))
    ax_a3.set_ylim((-0.02, 1.02))

    ax_a3.text(
        0.50, 0.91,
        "Readout depends on dynamics & gene networks",
        fontsize=6.4, fontweight="bold", color=DARK, ha="center", va="center",
    )

    box_specs = (
        (0.01, 0.08, 0.295, 0.67, BLUE_BG, BLUE, BLUE_DARK,
         "Conc. + duration", "Longer input for\nanterior fates " + _cite(25, 83)),
        (0.355, 0.08, 0.315, 0.67, ORANGE_BG, ORANGE, ORANGE_TXT,
         "Downstream GRN", "Binding affinity,\nbuffering " + _cite(25, 30)),
        (0.720, 0.08, 0.265, 0.67, GREEN_BG, GREEN, GREEN_TXT,
         "Sharp domains", "Robust spatial\nboundaries"),
    )
    for bx, by, bw, bh, fc, ec, tc, hdr, body in box_specs:
        rect = mpatches.FancyBboxPatch(
            (bx, by), bw, bh,
            boxstyle="round,pad=0.012,rounding_size=0.035",
            facecolor=fc, edgecolor=ec, linewidth=0.8,
        )
        ax_a3.add_patch(rect)
        ax_a3.text(
            bx + 0.5 * bw, by + 0.74 * bh, hdr,
            fontsize=6.2, fontweight="bold", color=tc, ha="center", va="center",
        )
        ax_a3.text(
            bx + 0.5 * bw, by + 0.30 * bh, body,
            fontsize=6.0, color=DARK, ha="center", va="center",
        )

    ax_a3.annotate(
        "", xy=(0.343, 0.415), xytext=(0.317, 0.415),
        arrowprops=dict(arrowstyle="-|>", color=DARK, lw=0.9, shrinkA=0, shrinkB=0),
    )
    ax_a3.annotate(
        "", xy=(0.708, 0.415), xytext=(0.682, 0.415),
        arrowprops=dict(arrowstyle="-|>", color=DARK, lw=0.9, shrinkA=0, shrinkB=0),
    )

    # ------------------------------------------------------------------
    # PANEL (b): Top two network cards (true equal-mm aspect!) + periodic wave
    # ------------------------------------------------------------------
    b1_w_frac = 0.474
    b1_h_frac = 0.440
    ax_b1 = fig.add_axes((0.512, 0.460, b1_w_frac, b1_h_frac))
    ax_b1.axis("off")
    w_mm = b1_w_frac * fig_w_mm
    h_mm = b1_h_frac * fig_h_mm
    ax_b1.set_xlim((-0.8, w_mm + 0.8))
    ax_b1.set_ylim((-0.8, h_mm + 0.8))
    ax_b1.set_aspect("equal")

    # Left card: Classic 2-component activator-inhibitor (Ref. 20)
    c1_x = 0.6
    c1_w = 35.8
    card1 = mpatches.FancyBboxPatch(
        (c1_x, 0.8), c1_w, h_mm - 1.6,
        boxstyle="round,pad=0.4,rounding_size=1.8",
        facecolor="#F9FAFC", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_b1.add_patch(card1)
    c1_cx = c1_x + 0.5 * c1_w
    ax_b1.text(
        c1_cx, h_mm - 3.6, "Classic 2-component " + _cite(20),
        fontsize=6.6, fontweight="bold", color=DARK, ha="center", va="center",
    )

    # True circular nodes A and I
    r_node = 3.8
    ax1, ay1 = c1_x + 9.2, 20.4
    ix1, iy1 = c1_x + 26.6, 20.4
    ax_b1.add_patch(mpatches.Circle((ax1, ay1), r_node, facecolor=BLUE_BG, edgecolor=BLUE, lw=1.1))
    ax_b1.add_patch(mpatches.Circle((ix1, iy1), r_node, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=1.1))
    ax_b1.text(ax1, ay1, "A", fontsize=7.6, fontweight="bold", color=BLUE_DARK, ha="center", va="center")
    ax_b1.text(ix1, iy1, "I", fontsize=7.6, fontweight="bold", color=ORANGE_TXT, ha="center", va="center")
    ax_b1.text(ax1, ay1 - 5.6, "Activator", fontsize=6.0, color=BLUE_DARK, ha="center", va="center")
    ax_b1.text(ix1, iy1 - 5.6, "Inhibitor", fontsize=6.0, color=ORANGE_TXT, ha="center", va="center")

    # Self-activation curved loop on A
    self_arc = mpatches.FancyArrowPatch(
        (ax1 - 2.3, ay1 + 3.5), (ax1 + 2.3, ay1 + 3.5),
        connectionstyle="arc3,rad=-1.45",
        arrowstyle="-|>", mutation_scale=7.5, color=BLUE_DARK, lw=1.0,
    )
    ax_b1.add_patch(self_arc)
    ax_b1.text(ax1, ay1 + 8.6, "+", fontsize=7.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center")

    # Activation arrow A -> I
    arr_ai = mpatches.FancyArrowPatch(
        (ax1 + 4.3, ay1 + 1.8), (ix1 - 4.3, iy1 + 1.8),
        connectionstyle="arc3,rad=-0.28",
        arrowstyle="-|>", mutation_scale=7.5, color=BLUE_DARK, lw=1.0,
    )
    ax_b1.add_patch(arr_ai)
    ax_b1.text(c1_cx, ay1 + 4.8, "+", fontsize=6.8, fontweight="bold", color=BLUE_DARK, ha="center", va="center")

    # Inhibition arrow I -| A (crisp gap before A)
    arr_ia = mpatches.FancyArrowPatch(
        (ix1 - 4.3, iy1 - 1.8), (ax1 + 4.9, ay1 - 1.8),
        connectionstyle="arc3,rad=-0.28",
        arrowstyle="-", color=RED_TXT, lw=1.0,
    )
    ax_b1.add_patch(arr_ia)
    ax_b1.plot((ax1 + 4.9, ax1 + 4.9), (ay1 - 3.1, ay1 - 0.5), color=RED_TXT, lw=1.2)
    ax_b1.text(c1_cx, ay1 - 4.8, "−", fontsize=7.2, fontweight="bold", color=RED_TXT, ha="center", va="center")

    ax_b1.text(
        c1_cx, 6.4,
        r"Local activation, long-range" + "\n" + r"inhibition ($D_I > D_A$)",
        fontsize=6.0, color=DARK, ha="center", va="center",
    )

    # Right card: Multi-component with cell-autonomous factor (Ref. 36)
    c2_x = c1_x + c1_w + 2.4
    c2_w = w_mm - c2_x - 0.6
    card2 = mpatches.FancyBboxPatch(
        (c2_x, 0.8), c2_w, h_mm - 1.6,
        boxstyle="round,pad=0.4,rounding_size=1.8",
        facecolor="#F9FAFC", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_b1.add_patch(card2)
    c2_cx = c2_x + 0.5 * c2_w
    ax_b1.text(
        c2_cx, h_mm - 3.6, "Multi-component " + _cite(36),
        fontsize=6.6, fontweight="bold", color=DARK, ha="center", va="center",
    )

    # True circular nodes A, I (diffusing) and C (cell-autonomous, dashed)
    r_tri = 3.3
    ax2, ay2 = c2_x + 8.6, 25.4
    ix2, iy2 = c2_x + c2_w - 8.6, 25.4
    cx2, cy2 = c2_cx, 15.2
    ax_b1.add_patch(mpatches.Circle((ax2, ay2), r_tri, facecolor=BLUE_BG, edgecolor=BLUE, lw=1.0))
    ax_b1.add_patch(mpatches.Circle((ix2, iy2), r_tri, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=1.0))
    ax_b1.add_patch(
        mpatches.Circle((cx2, cy2), r_tri, facecolor=PURPLE_BG, edgecolor=PURPLE, lw=1.1, ls="--")
    )
    ax_b1.text(ax2, ay2, "A", fontsize=7.2, fontweight="bold", color=BLUE_DARK, ha="center", va="center")
    ax_b1.text(ix2, iy2, "I", fontsize=7.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="center")
    ax_b1.text(cx2, cy2, "C", fontsize=7.2, fontweight="bold", color=PURPLE, ha="center", va="center")

    # Arrows among A, I, C
    ax_b1.annotate(
        "", xy=(ix2 - 4.0, iy2), xytext=(ax2 + 4.0, ay2),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.95),
    )
    ax_b1.annotate(
        "", xy=(cx2 - 3.2, cy2 + 2.5), xytext=(ax2 + 1.8, ay2 - 3.3),
        arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=0.9),
    )
    ax_b1.annotate(
        "", xy=(ax2 + 3.4, ay2 - 2.2), xytext=(cx2 - 1.5, cy2 + 3.4),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.9),
    )
    # Inhibitory T-bar I -| C
    ax_b1.plot((ix2 - 2.3, cx2 + 2.9), (iy2 - 2.8, cy2 + 2.9), color=RED_TXT, lw=0.95)
    ax_b1.plot((cx2 + 1.8, cx2 + 4.0), (cy2 + 3.8, cy2 + 2.0), color=RED_TXT, lw=1.15)

    ax_b1.text(
        c2_x + c2_w - 6.6, 15.2, "Cell-\nauton.",
        fontsize=6.0, color=PURPLE, ha="center", va="center",
    )
    ax_b1.text(
        c2_cx, 6.4,
        r"Immobile C allows $D_I = D_A$" + "\n(any diffusion ratio)",
        fontsize=6.0, color=PURPLE, ha="center", va="center",
    )

    # Bottom axes: stationary periodic Turing wave
    ax_b2 = fig.add_axes((0.576, 0.115, 0.402, 0.285))
    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)

    xw = np.linspace(0.0, 3.0, 320)
    cos_term = 0.5 * (1.0 + np.cos(2.0 * np.pi * (xw - 0.5)))
    y_act = 0.14 + 0.72 * (cos_term ** 2.3)
    y_inh = 0.28 + 0.36 * cos_term

    ax_b2.plot(xw, y_act, color=BLUE, lw=1.7, label="Activator (local)")
    ax_b2.plot(xw, y_inh, color=ORANGE, lw=1.4, ls="--", label="Inhibitor (broad)")

    ax_b2.annotate(
        "", xy=(1.50, 0.94), xytext=(0.50, 0.94),
        arrowprops=dict(arrowstyle="<->", color=DARK, lw=0.85),
    )
    ax_b2.text(
        1.00, 1.00, r"Wavelength $\lambda$",
        fontsize=6.2, color=DARK, ha="center", va="bottom",
    )

    ax_b2.legend(
        loc="upper right", frameon=False, fontsize=6.1,
        handlelength=1.6, labelspacing=0.25, borderaxespad=0.2,
    )
    ax_b2.set_xlim((0.0, 3.0))
    ax_b2.set_ylim((0.0, 1.28))
    ax_b2.set_xticks((0.0, 1.0, 2.0, 3.0))
    ax_b2.set_yticks((0.0, 0.5, 1.0))
    ax_b2.set_xlabel("Spatial coordinate (illustrative)", fontsize=7.3, color=DARK, labelpad=2.5)
    ax_b2.set_ylabel("Activity", fontsize=7.3, color=DARK, labelpad=3)

    return fig


def main():
    idx = 1
    outdir = sys.argv[idx] if len(sys.argv) > idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig49_1_morphogen_reaction_diffusion")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()