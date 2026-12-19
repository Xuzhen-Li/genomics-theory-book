# FILE: fig48_2_enhancer_condensates.py
"""Figure 48.2: Biomolecular condensates at enhancers and tests of intracellular phase separation.

Illustrative two-panel schematic grounded in Chapter 48 (refs 1, 34, 35, 36, 39,
84, 85, 86, 87). Not raw empirical data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

MM = 1.0 / 25.4
SEED = 20261126

# House palette (STYLE_SPEC_batch8_v2.md)
BLUE = "#1F72AE"
BLUE_TXT = "#145280"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
GREY_DARK = "#4A4A4A"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
DROPLET_BG = "#EAF1F8"
PURPLE_BG = "#ECEBF5"


def _cite(*nums):
    """Build a bracketed citation string without numeric bracket literals."""
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_lum(rgb):
    r, g, b = rgb

    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def _contrast_ratio(fg_color, bg_color):
    fg_r, fg_g, fg_b, fg_a = mcolors.to_rgba(fg_color)
    bg_r, bg_g, bg_b, _ = mcolors.to_rgba(bg_color)
    comp = (
        fg_r * fg_a + bg_r * (1.0 - fg_a),
        fg_g * fg_a + bg_g * (1.0 - fg_a),
        fg_b * fg_a + bg_b * (1.0 - fg_a),
    )
    l1 = _rel_lum(comp)
    l2 = _rel_lum((bg_r, bg_g, bg_b))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated typography, WCAG contrast, bounds, and overlap gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w = fig.bbox.width
    fig_h = fig.bbox.height

    errors = []
    text_boxes = []
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible():
            continue
        txt = t.get_text().strip()
        if not txt:
            continue

        # 1. Font size >= 6.0 pt
        fs = float(t.get_fontsize())
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {txt!r}")

        # 2. WCAG contrast >= 4.5:1
        bg = getattr(t, "_bg_color", None)
        bbox_patch = t.get_bbox_patch()
        if bg is None and bbox_patch is not None and bbox_patch.get_visible():
            fc = bbox_patch.get_facecolor()
            fr, fg_c, fb, fa = mcolors.to_rgba(fc)
            if fa > 0.0:
                bg = (
                    fr * fa + 1.0 * (1.0 - fa),
                    fg_c * fa + 1.0 * (1.0 - fa),
                    fb * fa + 1.0 * (1.0 - fa),
                    1.0,
                )
        if bg is None:
            bg = "#FFFFFF"
        cr = _contrast_ratio(t.get_color(), bg)
        if cr < 4.5:
            errors.append(f"Contrast {cr:.2f} < 4.5 for {txt!r} (fg={t.get_color()}, bg={bg})")

        # 3. Inside figure bounds with >= 2 px margin
        tb = matplotlib.text.Text.get_window_extent(t, renderer)
        x0, y0, x1, y1 = tb.extents
        if x0 < 2.0 or y0 < 2.0 or x1 > fig_w - 2.0 or y1 > fig_h - 2.0:
            errors.append(
                f"Text out of bounds ({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f}) "
                f"vs ({fig_w:.1f},{fig_h:.1f}): {txt!r}"
            )
        text_boxes.append((txt, x0, y0, x1, y1))

    # 4. Pairwise text-text non-overlap check
    n_tb = len(text_boxes)
    for i in range(n_tb):
        txt_i, ax0, ay0, ax1, ay1 = text_boxes[i]
        for j in range(i + 1, n_tb):
            txt_j, bx0, by0, bx1, by1 = text_boxes[j]
            if (ax0 < bx1 - 1.0) and (ax1 > bx0 + 1.0) and (ay0 < by1 - 1.0) and (ay1 > by0 + 1.0):
                errors.append(f"Text overlap: {txt_i!r} vs {txt_j!r}")

    # 5. Annotation text inside data axes does not cross the axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ax_b = ax.get_window_extent(renderer=renderer)
        ax0, ay0, ax1, ay1 = ax_b.extents
        for t in ax.texts:
            if not t.get_visible() or not t.get_text().strip():
                continue
            tb = matplotlib.text.Text.get_window_extent(t, renderer)
            x0, y0, x1, y1 = tb.extents
            if x0 < ax0 + 0.5 or y0 < ay0 + 0.5 or x1 > ax1 - 0.5 or y1 > ay1 - 0.5:
                errors.append(
                    f"Data-axes annotation crosses frame: {t.get_text().strip()!r}"
                )

    if errors:
        raise RuntimeError("Figure gate failed:\n  " + "\n  ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300, facecolor="white")
    fig.savefig(path_noext + ".svg", facecolor="white")


def _draw_card(ax, x, y, w, h, facecolor, edgecolor, lw=0.65, radius=2.0, zorder=1):
    box = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(box)


def _draw_wavy_line(ax, x0, y0, x1, y1, amp=1.0, cycles=2.5, color=BLUE, lw=0.8, ls="-", zorder=4):
    """Draw a smooth sinusoidal wavy connector between (x0, y0) and (x1, y1)."""
    t = np.linspace(0.0, 1.0, 50)
    dx = x1 - x0
    dy = y1 - y0
    length = np.hypot(dx, dy)
    if length < 1e-6:
        return
    nx = -dy / length
    ny = dx / length
    wave = amp * np.sin(2.0 * np.pi * cycles * t) * np.sin(np.pi * t)
    xs = x0 + dx * t + nx * wave
    ys = y0 + dy * t + ny * wave
    ax.plot(xs, ys, color=color, lw=lw, linestyle=ls, zorder=zorder)


def _draw_pill(ax, cx, cy, w, h, facecolor, edgecolor, label, text_color, fontsize=6.3, zorder=6):
    box = mpatches.FancyBboxPatch(
        (cx - 0.5 * w, cy - 0.5 * h),
        w,
        h,
        boxstyle="round,pad=0.0,rounding_size=2.2",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=0.75,
        zorder=zorder,
    )
    ax.add_patch(box)
    txt = ax.text(
        cx,
        cy,
        label,
        fontsize=fontsize,
        fontweight="bold",
        color=text_color,
        ha="center",
        va="center",
        zorder=zorder + 1,
    )
    txt._bg_color = facecolor
    return txt


def build_figure(outdir):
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

    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters & titles
    fig.text(0.012, 0.935, "a", fontsize=10, fontweight="bold", va="bottom", ha="left", color=BLACK)
    fig.text(
        0.036,
        0.937,
        "Enhancer condensate & RNA feedback",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )
    fig.text(0.505, 0.935, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color=BLACK)
    fig.text(
        0.529,
        0.937,
        "Competing models & endogenous-level tests",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )

    # ------------------------------------------------------------------
    # PANEL (a): Enhancer condensate assembly + RNA-mediated feedback
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.030, 0.476, 0.890))
    ax_a.axis("off")
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)

    # Top container: Enhancer condensate scene
    _draw_card(ax_a, 1.0, 38.0, 98.0, 60.5, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.65, radius=2.2)

    t_drop_hdr = ax_a.text(
        50.0,
        94.6,
        "Membraneless enhancer condensate " + _cite(1, 36),
        fontsize=6.7,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    t_drop_hdr._bg_color = "#FAFAFA"

    # Translucent condensate droplet enclosing enhancer & promoter machinery
    droplet = mpatches.Ellipse(
        (50.0, 71.0),
        88.0,
        40.5,
        facecolor=DROPLET_BG,
        edgecolor=BLUE,
        linewidth=1.1,
        linestyle="--",
        zorder=2,
    )
    ax_a.add_patch(droplet)

    # Chromatin / DNA backbone running through lower zone of droplet
    xdna = np.linspace(5.0, 95.0, 120)
    ydna = 51.8 + 1.5 * np.sin((xdna - 10.0) * 0.075)
    ax_a.plot(xdna, ydna, color=GREY_DARK, lw=1.7, zorder=3)

    # Enhancer binding-site cluster (5 closely spaced orange motifs)
    site_xs = (17.0, 24.5, 32.0, 39.5, 47.0)
    for sx in site_xs:
        sy = 51.8 + 1.5 * np.sin((sx - 10.0) * 0.075)
        site = mpatches.Rectangle((sx - 2.3, sy - 1.3), 4.6, 2.6, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.5, zorder=4)
        ax_a.add_patch(site)

    # Promoter box & bent TSS arrow on the right
    prom_x = 73.0
    prom_y = 51.8 + 1.5 * np.sin((prom_x - 10.0) * 0.075)
    prom_box = mpatches.Rectangle((prom_x - 5.5, prom_y - 1.4), 11.0, 2.8, facecolor=PURPLE, edgecolor=BLACK, lw=0.45, zorder=4)
    ax_a.add_patch(prom_box)
    ax_a.plot((prom_x + 4.5, prom_x + 4.5), (prom_y + 1.4, prom_y + 6.4), color=BLACK, lw=0.95, zorder=5)
    ax_a.annotate(
        "",
        xy=(prom_x + 11.8, prom_y + 6.4),
        xytext=(prom_x + 4.3, prom_y + 6.4),
        arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=0.95, mutation_scale=8),
        zorder=5,
    )

    # Enhancer cluster bracket & label below DNA
    ax_a.plot((14.5, 14.5, 49.5, 49.5), (49.2, 47.6, 47.6, 49.2), color=ORANGE_TXT, lw=0.7, zorder=4)
    t_enh = ax_a.text(
        32.0,
        42.6,
        "Enhancer binding-site cluster\n(number, density & affinity " + _cite(39) + ")",
        fontsize=6.0,
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    t_enh._bg_color = "#FAFAFA"

    t_prom = ax_a.text(
        75.5,
        43.8,
        "Promoter\n(TSS)",
        fontsize=6.1,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=5,
    )
    t_prom._bg_color = "#FAFAFA"

    # Transcription factors (TF) aligned directly above enhancer binding sites 1, 3, 5
    tf_xs = (17.0, 32.0, 47.0)
    for tx in tf_xs:
        ty = 60.8
        _draw_pill(ax_a, tx, ty, w=9.2, h=5.6, facecolor=ORANGE, edgecolor=ORANGE_TXT, label="TF", text_color=BLACK, fontsize=6.1)
        sy = 51.8 + 1.5 * np.sin((tx - 10.0) * 0.075)
        ax_a.plot((tx, tx), (sy + 1.3, ty - 2.8), color=ORANGE_TXT, lw=0.85, zorder=5)

    # BRD4, Mediator, RNA Pol II inside droplet
    _draw_pill(ax_a, 23.0, 77.8, w=14.8, h=7.2, facecolor=GREEN, edgecolor=GREEN_TXT, label="BRD4", text_color=BLACK, fontsize=6.4)
    _draw_pill(ax_a, 45.5, 76.6, w=19.2, h=7.8, facecolor=BLUE, edgecolor=BLUE_TXT, label="Mediator", text_color="#FFFFFF", fontsize=6.5)
    _draw_pill(ax_a, 71.0, 68.2, w=18.0, h=7.8, facecolor=PURPLE, edgecolor=BLACK, label="RNA Pol II", text_color="#FFFFFF", fontsize=6.3)

    # Wavy multivalent IDR contacts linking TFs, BRD4, Mediator, and Pol II
    _draw_wavy_line(ax_a, 17.5, 63.8, 22.0, 74.0, amp=1.0, cycles=2.0, color=BLUE_TXT, lw=0.85, zorder=5)
    _draw_wavy_line(ax_a, 32.0, 63.8, 40.5, 72.5, amp=1.0, cycles=2.0, color=BLUE_TXT, lw=0.85, zorder=5)
    _draw_wavy_line(ax_a, 47.0, 63.8, 47.0, 72.5, amp=1.0, cycles=2.0, color=BLUE_TXT, lw=0.85, zorder=5)
    _draw_wavy_line(ax_a, 30.6, 77.3, 35.6, 76.9, amp=0.8, cycles=1.5, color=GREEN_TXT, lw=0.85, zorder=5)
    _draw_wavy_line(ax_a, 55.3, 74.8, 62.0, 70.6, amp=0.9, cycles=2.0, color=PURPLE, lw=0.85, zorder=5)

    # Nascent RNA emerging from RNA Pol II cleanly inside right side of droplet
    _draw_wavy_line(ax_a, 80.2, 69.2, 90.0, 72.6, amp=1.2, cycles=2.5, color=RED, lw=1.1, zorder=5)
    t_rna = ax_a.text(85.2, 75.8, "RNA", fontsize=6.1, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6)
    t_rna._bg_color = DROPLET_BG

    # Cleanly seated inside upper-right interior of the droplet (well clear of dashed arc)
    t_idr = ax_a.text(
        69.2,
        82.2,
        "Multivalent IDR\ncontacts " + _cite(35, 36),
        fontsize=6.0,
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    t_idr._bg_color = DROPLET_BG

    # Bottom container: RNA-mediated feedback between initiation and elongation
    _draw_card(ax_a, 1.0, 1.5, 98.0, 29.8, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.65, radius=2.2)
    t_fb_hdr = ax_a.text(
        50.0,
        27.7,
        "RNA-mediated feedback: initiation vs. elongation " + _cite(34),
        fontsize=6.5,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    t_fb_hdr._bg_color = "#FAFAFA"

    # Left feedback box: Initiation (low RNA) -> assembly
    _draw_card(ax_a, 3.8, 4.0, 41.2, 19.2, facecolor=GREEN_BG, edgecolor=GREEN, lw=0.8, radius=1.8, zorder=2)
    t_init1 = ax_a.text(24.4, 18.4, "Initiation (low RNA)", fontsize=6.4, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)
    t_init2 = ax_a.text(24.4, 11.8, "Promotes assembly", fontsize=6.1, color=BLACK, ha="center", va="center", zorder=4)
    t_init1._bg_color = GREEN_BG
    t_init2._bg_color = GREEN_BG
    _draw_wavy_line(ax_a, 17.0, 7.0, 31.8, 7.0, amp=0.9, cycles=2.5, color=GREEN_TXT, lw=1.0, zorder=4)

    # Right feedback box: Elongation (high RNA) -> dissolution
    _draw_card(ax_a, 55.0, 4.0, 41.2, 19.2, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.8, radius=1.8, zorder=2)
    t_elon1 = ax_a.text(75.6, 18.4, "Elongation (high RNA)", fontsize=6.4, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=4)
    t_elon2 = ax_a.text(75.6, 11.8, "Drives dissolution", fontsize=6.1, color=BLACK, ha="center", va="center", zorder=4)
    t_elon1._bg_color = ORANGE_BG
    t_elon2._bg_color = ORANGE_BG
    _draw_wavy_line(ax_a, 62.0, 7.6, 73.5, 7.6, amp=0.8, cycles=2.0, color=ORANGE_TXT, lw=0.95, zorder=4)
    _draw_wavy_line(ax_a, 70.0, 6.2, 81.5, 6.2, amp=0.8, cycles=2.0, color=RED_TXT, lw=0.95, zorder=4)
    _draw_wavy_line(ax_a, 78.0, 7.6, 89.5, 7.6, amp=0.8, cycles=2.0, color=ORANGE_TXT, lw=0.95, zorder=4)

    # Connecting cycle arrows between Initiation and Elongation
    ax_a.annotate(
        "",
        xy=(54.5, 16.2),
        xytext=(45.5, 16.2),
        arrowprops=dict(arrowstyle="-|>", color=GREY_DARK, lw=1.0, mutation_scale=8),
        zorder=5,
    )
    ax_a.annotate(
        "",
        xy=(45.5, 10.2),
        xytext=(54.5, 10.2),
        arrowprops=dict(arrowstyle="-|>", color=GREY_DARK, lw=1.0, linestyle="--", mutation_scale=8),
        zorder=5,
    )

    # Clear vertical feedback arrows in the 6.7-unit gap between Top and Bottom cards
    ax_a.annotate(
        "",
        xy=(24.4, 37.8),
        xytext=(24.4, 31.4),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=1.15, mutation_scale=9),
        zorder=6,
    )
    ax_a.text(28.0, 34.6, "Assembly", fontsize=6.0, color=GREEN_TXT, fontweight="bold", ha="left", va="center")

    ax_a.annotate(
        "",
        xy=(75.6, 31.4),
        xytext=(75.6, 37.8),
        arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=1.15, mutation_scale=9),
        zorder=6,
    )
    ax_a.text(72.0, 34.6, "Dissolution", fontsize=6.0, color=ORANGE_TXT, fontweight="bold", ha="right", va="center")

    # ------------------------------------------------------------------
    # PANEL (b): Three competing models + Quantitative endogenous criteria
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.505, 0.030, 0.483, 0.890))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)

    card_w = 31.4
    card_y = 43.0
    card_h = 55.5
    x1, x2, x3 = (1.0, 34.3, 67.6)

    # --- Model 1: LLPS droplet ---
    _draw_card(ax_b, x1, card_y, card_w, card_h, facecolor="#FAFAFA", edgecolor=BLUE, lw=0.75, radius=2.0)
    _draw_card(ax_b, x1 + 0.9, card_y + card_h - 9.2, card_w - 1.8, 8.2, facecolor=BLUE_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_m1 = ax_b.text(x1 + 0.5 * card_w, card_y + card_h - 5.1, "LLPS droplet", fontsize=6.5, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=4)
    t_m1._bg_color = BLUE_BG

    cx1, cy1 = x1 + 0.5 * card_w, 74.5
    mini_drop = mpatches.Circle((cx1, cy1), radius=10.0, facecolor=DROPLET_BG, edgecolor=BLUE, lw=0.95, ls="--", zorder=2)
    ax_b.add_patch(mini_drop)
    in_pts = (
        (-5.0, 3.6, BLUE),
        (-1.1, 4.9, ORANGE),
        (3.6, 3.4, GREEN),
        (-5.5, -1.4, PURPLE),
        (-0.5, 0.2, BLUE),
        (4.3, -1.0, ORANGE),
        (-2.6, -4.9, GREEN),
        (2.5, -4.6, PURPLE),
    )
    for dx, dy, col in in_pts:
        dot = mpatches.Circle((cx1 + dx, cy1 + dy), radius=1.8, facecolor=col, edgecolor="#FFFFFF", lw=0.4, zorder=4)
        ax_b.add_patch(dot)
    ax_b.plot((cx1 - 5.0, cx1 - 0.5, cx1 + 3.6), (cy1 + 3.6, cy1 + 0.2, cy1 + 3.4), color=BLUE_TXT, lw=0.55, ls=":", zorder=3)
    ax_b.plot((cx1 - 2.6, cx1 - 0.5, cx1 + 4.3), (cy1 - 4.9, cy1 + 0.2, cy1 - 1.0), color=BLUE_TXT, lw=0.55, ls=":", zorder=3)
    for dx, dy, col in ((-12.4, 7.8, BLUE), (12.2, -7.2, ORANGE), (11.6, 8.6, GREEN)):
        dot = mpatches.Circle((cx1 + dx, cy1 + dy), radius=1.3, facecolor=col, edgecolor="none", alpha=0.85, zorder=4)
        ax_b.add_patch(dot)

    t_s1 = ax_b.text(cx1, 60.4, "Phase boundary", fontsize=6.0, color=BLUE_TXT, ha="center", va="center", zorder=4)
    t_s1._bg_color = "#FAFAFA"
    t_m1_ft = ax_b.text(
        cx1,
        50.4,
        "Multivalent weak\ndemixing " + _cite(1, 36),
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=4,
    )
    t_m1_ft._bg_color = "#FAFAFA"

    # --- Model 2: Specific binding ---
    _draw_card(ax_b, x2, card_y, card_w, card_h, facecolor="#FAFAFA", edgecolor=GREEN, lw=0.75, radius=2.0)
    _draw_card(ax_b, x2 + 0.9, card_y + card_h - 9.2, card_w - 1.8, 8.2, facecolor=GREEN_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_m2 = ax_b.text(x2 + 0.5 * card_w, card_y + card_h - 5.1, "Specific binding", fontsize=6.5, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)
    t_m2._bg_color = GREEN_BG

    cx2 = x2 + 0.5 * card_w
    ax_b.plot((x2 + 3.2, x2 + card_w - 3.2), (66.5, 66.5), color=GREY_DARK, lw=1.4, zorder=3)
    for sx in (cx2 - 7.5, cx2, cx2 + 7.5):
        m_rect = mpatches.Rectangle((sx - 2.3, 65.4), 4.6, 2.2, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.45, zorder=4)
        ax_b.add_patch(m_rect)
        p1 = mpatches.Rectangle((sx - 2.5, 68.2), 5.0, 4.4, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.55, zorder=4)
        ax_b.add_patch(p1)
        p2 = mpatches.RegularPolygon((sx, 75.6), numVertices=6, radius=2.8, facecolor=BLUE, edgecolor=BLUE_TXT, lw=0.55, zorder=4)
        ax_b.add_patch(p2)
    bridge = mpatches.FancyBboxPatch(
        (cx2 - 10.5, 79.4),
        21.0,
        4.1,
        boxstyle="round,pad=0.0,rounding_size=1.0",
        facecolor=PURPLE,
        edgecolor=BLACK,
        lw=0.45,
        zorder=4,
    )
    ax_b.add_patch(bridge)
    t_no_ph = ax_b.text(cx2, 60.4, "No phase boundary", fontsize=6.0, color=GREEN_TXT, ha="center", va="center", zorder=4)
    t_no_ph._bg_color = "#FAFAFA"

    t_m2_ft = ax_b.text(
        cx2,
        50.4,
        "High-specificity\nassembly " + _cite(86),
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=4,
    )
    t_m2_ft._bg_color = "#FAFAFA"

    # --- Model 3: Collapsed polymer globule ---
    _draw_card(ax_b, x3, card_y, card_w, card_h, facecolor="#FAFAFA", edgecolor=ORANGE, lw=0.75, radius=2.0)
    _draw_card(ax_b, x3 + 0.9, card_y + card_h - 9.2, card_w - 1.8, 8.2, facecolor=ORANGE_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_m3 = ax_b.text(x3 + 0.5 * card_w, card_y + card_h - 5.1, "Collapsed globule", fontsize=6.5, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=4)
    t_m3._bg_color = ORANGE_BG

    cx3, cy3 = x3 + 0.5 * card_w, 74.5
    # Dense compacted chromatin polymer ball
    tt = np.linspace(0.0, 2.0 * np.pi, 360)
    gx = cx3 + 8.0 * np.sin(3.0 * tt + 0.4) * np.cos(2.0 * tt) + 2.2 * np.cos(5.0 * tt)
    gy = cy3 + 7.8 * np.cos(2.0 * tt - 0.3) * np.sin(3.0 * tt + 0.6) + 2.0 * np.sin(7.0 * tt)
    ax_b.plot(gx, gy, color=GREY_DARK, lw=1.1, zorder=3)
    # Sparse HP1 binders sitting on polymer without a separated liquid HP1 pool
    hp1_idx = (25, 95, 165, 240, 310)
    for idx_h in hp1_idx:
        hx = gx[idx_h]
        hy = gy[idx_h]
        hd = mpatches.Circle((hx, hy), radius=1.55, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.45, zorder=5)
        ax_b.add_patch(hd)
    for p_a, p_b in ((25, 240), (95, 310)):
        ax_b.plot((gx[p_a], gx[p_b]), (gy[p_a], gy[p_b]), color=RED, lw=0.7, ls=":", zorder=4)

    t_s3 = ax_b.text(cx3, 60.4, "No HP1 liquid pool", fontsize=6.0, color=ORANGE_TXT, ha="center", va="center", zorder=4)
    t_s3._bg_color = "#FAFAFA"
    t_m3_ft = ax_b.text(
        cx3,
        50.4,
        "Compacted polymer\nfoci " + _cite(87),
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=4,
    )
    t_m3_ft._bg_color = "#FAFAFA"

    # --- Bottom card: Quantitative endogenous-level criteria ---
    _draw_card(ax_b, 1.0, 1.5, 98.0, 38.0, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.65, radius=2.2)
    _draw_card(ax_b, 2.0, 30.2, 96.0, 8.2, facecolor=PURPLE_BG, edgecolor="none", lw=0.0, radius=1.4, zorder=2)
    t_crit_hdr = ax_b.text(
        50.0,
        34.3,
        "Quantitative endogenous-level criteria " + _cite(84, 85, 86),
        fontsize=6.7,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=4,
    )
    t_crit_hdr._bg_color = PURPLE_BG

    criteria = (
        ("1", "Measure at endogenous physiological abundance " + _cite(84)),
        ("2", "Apply cellular controls beyond phenomenology " + _cite(84, 85)),
        ("3", "Separate phase separation from specific binding " + _cite(84, 86)),
    )
    row_ys = (24.2, 15.2, 6.2)
    for idx_r in range(len(criteria)):
        num_str, desc = criteria[idx_r]
        ry = row_ys[idx_r]
        badge = mpatches.Circle((6.2, ry), radius=2.5, facecolor=PURPLE, edgecolor="none", zorder=4)
        ax_b.add_patch(badge)
        t_num = ax_b.text(6.2, ry, num_str, fontsize=6.2, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=5)
        t_num._bg_color = PURPLE
        t_desc = ax_b.text(10.8, ry, desc, fontsize=6.2, color=BLACK, ha="left", va="center", zorder=5)
        t_desc._bg_color = "#FAFAFA"

    _ = rng.random()

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig48_2_enhancer_condensates")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Render Figure 48.2.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()