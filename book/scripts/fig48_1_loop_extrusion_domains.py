# FILE: fig48_1_loop_extrusion_domains.py
"""Figure 48.1: Chromatin domains, loops and loop extrusion.

Illustrative two-panel schematic grounded in Chapter 48 (refs 7, 8, 9, 23, 27,
28, 31, 32, 67, 127). Not raw empirical data.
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

    # 4. Pairwise text-text non-overlap check (with 1 px tolerance)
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


def _build_hic_matrix(n, boundaries, comp_sign, with_tads=True, rng=None):
    """Create a stylized symmetric Hi-C contact matrix for schematic plotting."""
    idx = np.arange(n)
    ii, jj = np.meshgrid(idx, idx, indexing="ij")
    dist = np.abs(ii - jj).astype(float)

    # Distance-dependent polymer contact decay
    mat = 0.52 * np.power(dist + 1.30, -0.78)

    # Assign TAD index and compartment (+1 active A, -1 inactive B)
    comp = np.zeros(n, dtype=float)
    tad_id = np.zeros(n, dtype=int)
    for k in range(len(boundaries) - 1):
        s_idx = k
        e_idx = k + 1
        lo = boundaries[s_idx]
        hi = boundaries[e_idx]
        comp[lo:hi] = comp_sign[s_idx]
        tad_id[lo:hi] = k

    same_comp = (comp[:, None] * comp[None, :]) > 0
    diff_comp = ~same_comp

    # Compartment checkerboard (clearer and stronger upon cohesin loss, refs 27, 28, 31, 32)
    same_boost = 0.19 if with_tads else 0.34
    diff_scale = 0.36 if with_tads else 0.16
    mat = np.where(same_comp, mat * 1.35 + same_boost, mat)
    mat = np.where(diff_comp & (dist > 1.0), mat * diff_scale, mat)

    if with_tads:
        same_tad = tad_id[:, None] == tad_id[None, :]
        mat = np.where(same_tad, mat * 1.75 + 0.16, mat)
        # Focal corner peaks at convergent CTCF loop anchors
        for k in range(len(boundaries) - 1):
            s_idx = k
            e_idx = k + 1
            lo = boundaries[s_idx] + 1
            hi = boundaries[e_idx] - 2
            if hi - lo >= 6:
                g = np.exp(-(((ii - lo) ** 2 + (jj - hi) ** 2) / 3.8))
                g2 = np.exp(-(((ii - hi) ** 2 + (jj - lo) ** 2) / 3.8))
                mat = mat + 0.56 * (g + g2)

    if rng is not None:
        noise = rng.normal(0.0, 0.012, size=(n, n))
        noise = 0.5 * (noise + noise.T)
        mat = np.clip(mat + noise, 0.0, 1.0)
    else:
        mat = np.clip(mat, 0.0, 1.0)
    return mat


def _plot_rotated_hic(ax, mat, cmap, vmax=0.90):
    """Plot upper triangle of a contact matrix rotated 45 degrees with crisp clipping."""
    n = len(mat)
    grid = np.arange(n + 1, dtype=float)
    ii, jj = np.meshgrid(grid, grid, indexing="ij")
    xx = 0.5 * (ii + jj)
    yy = 0.5 * (jj - ii)

    masked = np.ma.masked_where(np.tril(np.ones((n, n), dtype=bool), k=-1), mat)
    mesh = ax.pcolormesh(
        xx,
        yy,
        masked,
        cmap=cmap,
        vmin=0.0,
        vmax=vmax,
        shading="flat",
        rasterized=True,
    )
    tri_pts = ((0.0, 0.0), (0.5 * n, 0.5 * n), (float(n), 0.0))
    clip_poly = mpatches.Polygon(tri_pts, closed=True, transform=ax.transData)
    mesh.set_clip_path(clip_poly)
    ax.plot((0.0, 0.5 * n, float(n), 0.0), (0.0, 0.5 * n, 0.0, 0.0), color=GREY_DARK, lw=0.7, zorder=6)
    return mesh


def _draw_ctcf_chevron(ax, cx, cy, direction, width, height, color, lw=0.5):
    """Draw a filled right-pointing (> : +1) or left-pointing (< : -1) CTCF motif."""
    hw = 0.5 * width
    hh = 0.5 * height
    if direction > 0:
        pts = (
            (cx - hw, cy - hh),
            (cx + 0.15 * hw, cy - hh),
            (cx + hw, cy),
            (cx + 0.15 * hw, cy + hh),
            (cx - hw, cy + hh),
        )
    else:
        pts = (
            (cx + hw, cy - hh),
            (cx - 0.15 * hw, cy - hh),
            (cx - hw, cy),
            (cx - 0.15 * hw, cy + hh),
            (cx + hw, cy + hh),
        )
    poly = mpatches.Polygon(pts, closed=True, facecolor=color, edgecolor="#FFFFFF", linewidth=lw, zorder=5)
    ax.add_patch(poly)


def _draw_cohesin_ring(ax, cx, cy, rx, ry, lw=2.1):
    """Draw a stylized cohesin ring encircling chromatin."""
    outer = mpatches.Ellipse((cx, cy), 2.0 * rx, 2.0 * ry, facecolor="none", edgecolor=BLUE, lw=lw, zorder=6)
    inner = mpatches.Ellipse(
        (cx, cy), 2.0 * rx, 2.0 * ry, facecolor="none", edgecolor="#8BC1E8", lw=0.6, linestyle="--", zorder=7
    )
    ax.add_patch(outer)
    ax.add_patch(inner)


def _draw_rounded_card(ax, x, y, w, h, facecolor, edgecolor, lw=0.65, radius=2.0, zorder=1):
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
        "Hi-C map: TADs, CTCF loops and compartments",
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
        "Loop extrusion vs. cohesin depletion",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )

    # Custom Hi-C white -> warm peach -> orange -> red -> dark crimson colormap
    hic_cmap = mcolors.LinearSegmentedColormap.from_list(
        "hic_reds",
        ("#FFFFFF", "#FDE8D2", "#F8B979", ORANGE, RED, "#7A0D0A"),
    )

    # ------------------------------------------------------------------
    # PANEL (a): Rotated Hi-C contact map + CTCF track + Compartment track
    # ------------------------------------------------------------------
    n_bins = 64
    boundaries = (0, 16, 34, 50, 64)
    comp_sign = (1.0, -1.0, 1.0, -1.0)
    mat_wt = _build_hic_matrix(n_bins, boundaries, comp_sign, with_tads=True, rng=rng)

    left_a = 0.060
    width_a = 0.408

    ax_hic = fig.add_axes((left_a, 0.360, width_a, 0.545))
    ax_hic.axis("off")
    ax_hic.set_xlim(-1.5, 66.5)
    ax_hic.set_ylim(-0.5, 45.5)

    mesh = _plot_rotated_hic(ax_hic, mat_wt, hic_cmap, vmax=0.90)

    # Highlight TAD 2 dashed triangle
    b1, b2 = 16.0, 34.0
    ax_hic.plot(
        (b1, 0.5 * (b1 + b2), b2),
        (0.0, 0.5 * (b2 - b1), 0.0),
        color=BLACK,
        lw=0.9,
        linestyle="--",
        zorder=7,
    )
    # Circle focal loop peak at TAD 3 apex
    b3 = 50.0
    lx3 = 0.5 * (b2 + b3)
    ly3 = 0.5 * (b3 - b2)
    loop_circle = mpatches.Circle((lx3, ly3), radius=1.9, facecolor="none", edgecolor=BLACK, lw=0.9, zorder=8)
    ax_hic.add_patch(loop_circle)

    # Subtle dotted diamonds highlighting A-A and B-B compartment checkerboard blocks
    ax_hic.plot((17.0, 25.0, 33.0, 25.0, 17.0), (17.0, 25.0, 17.0, 9.0, 17.0), color=BLUE_TXT, lw=0.75, ls=":", zorder=7)
    ax_hic.plot((33.0, 40.0, 49.0, 42.0, 33.0), (17.0, 24.0, 15.0, 8.0, 17.0), color=ORANGE_TXT, lw=0.75, ls=":", zorder=7)

    # Clean sky annotations (generous spacing, zero arrow-text crossings)
    ax_hic.annotate(
        "Active (A–A)\ncompartment",
        xy=(21.5, 21.5),
        xytext=(-1.2, 34.8),
        fontsize=6.2,
        color=BLUE_TXT,
        fontweight="bold",
        ha="left",
        va="center",
        arrowprops=dict(arrowstyle="->", color=BLUE_TXT, lw=0.75, shrinkA=1, shrinkB=2),
    )
    ax_hic.annotate(
        "Inactive (B–B)\ncompartment",
        xy=(43.5, 20.5),
        xytext=(66.2, 34.8),
        fontsize=6.2,
        color=ORANGE_TXT,
        fontweight="bold",
        ha="right",
        va="center",
        arrowprops=dict(arrowstyle="->", color=ORANGE_TXT, lw=0.75, shrinkA=1, shrinkB=2),
    )
    ax_hic.annotate(
        "TAD " + _cite(9) + "\nContact domain\n(median 185 kb " + _cite(8) + ")",
        xy=(22.8, 5.8),
        xytext=(-1.2, 21.5),
        fontsize=6.1,
        color=BLACK,
        ha="left",
        va="center",
        arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.75, shrinkA=1, shrinkB=2),
    )
    ax_hic.annotate(
        "CTCF loop\n>90% convergent " + _cite(8),
        xy=(lx3 + 1.5, ly3 + 1.4),
        xytext=(66.2, 21.0),
        fontsize=6.1,
        color=BLACK,
        ha="right",
        va="center",
        arrowprops=dict(arrowstyle="->", color=BLACK, lw=0.75, shrinkA=1, shrinkB=2),
    )

    # Compact horizontal colorbar cleanly centered well above sky labels
    ax_cb = fig.add_axes((0.200, 0.848, 0.132, 0.020))
    cb = fig.colorbar(mesh, cax=ax_cb, orientation="horizontal")
    cb.outline.set_linewidth(0.45)
    cb.set_ticks(())
    ax_cb.set_title("Relative contact freq.", fontsize=6.2, color=GREY_DARK, pad=2.5)
    fig.text(0.194, 0.858, "Low", fontsize=6.0, color=GREY_DARK, ha="right", va="center")
    fig.text(0.338, 0.858, "High", fontsize=6.0, color=GREY_DARK, ha="left", va="center")

    # CTCF motif track directly aligned below Hi-C diagonal
    ax_ctcf = fig.add_axes((left_a, 0.270, width_a, 0.082))
    ax_ctcf.axis("off")
    ax_ctcf.set_xlim(-1.5, 66.5)
    ax_ctcf.set_ylim(-1.0, 1.5)
    ax_ctcf.plot((0.5, 63.5), (0.15, 0.15), color=GREY_DARK, lw=0.9, zorder=2)

    # Convergent > ... < motif pairs framing each TAD
    ctcf_sites = (
        (1.8, 1),
        (14.4, -1),
        (17.6, 1),
        (32.4, -1),
        (35.6, 1),
        (48.4, -1),
        (51.6, 1),
        (62.2, -1),
    )
    for cx, direction in ctcf_sites:
        col = BLUE if direction > 0 else RED
        _draw_ctcf_chevron(ax_ctcf, cx, 0.15, direction, width=2.4, height=0.95, color=col)

    # Convergent pair arc indicators on TAD 2 & TAD 3
    for s_lo, s_hi in ((17.6, 32.4), (35.6, 48.4)):
        arc = mpatches.FancyArrowPatch(
            (s_lo + 1.0, 0.65),
            (s_hi - 1.0, 0.65),
            connectionstyle="arc3,rad=-0.22",
            arrowstyle="-",
            color=GREY_DARK,
            lw=0.65,
            linestyle="--",
            zorder=3,
        )
        ax_ctcf.add_patch(arc)

    fig.text(0.053, 0.312, "CTCF", fontsize=6.4, fontweight="bold", color=BLACK, ha="right", va="center")
    fig.text(
        left_a + 0.5 * width_a,
        0.260,
        "Convergent motifs (>  <) at TAD boundaries",
        fontsize=6.0,
        color=GREY_DARK,
        ha="center",
        va="center",
    )

    # Compartment eigenvector track (genuine data axes aligned with Hi-C bins)
    ax_comp = fig.add_axes((left_a, 0.100, width_a, 0.132))
    ax_comp.set_xlim(-1.5, 66.5)
    ax_comp.set_ylim(-1.25, 1.25)
    ax_comp.spines["top"].set_visible(False)
    ax_comp.spines["right"].set_visible(False)
    ax_comp.spines["left"].set_color(GREY_DARK)
    ax_comp.spines["bottom"].set_color(GREY_DARK)

    xs_bin = np.arange(n_bins, dtype=float) + 0.5
    eig = np.zeros(n_bins)
    for k in range(len(boundaries) - 1):
        s_idx = k
        e_idx = k + 1
        lo = boundaries[s_idx]
        hi = boundaries[e_idx]
        sign = comp_sign[s_idx]
        span = np.linspace(0.0, np.pi, hi - lo)
        eig[lo:hi] = sign * (0.55 + 0.40 * np.sin(span))

    ax_comp.axhline(0.0, color=GREY_DARK, lw=0.5, zorder=2)
    pos_mask = eig >= 0.0
    neg_mask = eig < 0.0
    ax_comp.bar(xs_bin[pos_mask], eig[pos_mask], width=1.02, color=BLUE, edgecolor="none", zorder=3)
    ax_comp.bar(xs_bin[neg_mask], eig[neg_mask], width=1.02, color=ORANGE, edgecolor="none", zorder=3)

    ax_comp.set_yticks((-0.85, 0.85))
    ax_comp.set_yticklabels(("B", "A"), fontsize=6.5, fontweight="bold")
    tl_b, tl_a = ax_comp.get_yticklabels()
    tl_b.set_color(ORANGE_TXT)
    tl_a.set_color(BLUE_TXT)

    ax_comp.set_xticks((8.0, 25.0, 42.0, 57.0))
    ax_comp.set_xticklabels(("TAD 1", "TAD 2", "TAD 3", "TAD 4"), fontsize=6.2, color=BLACK)
    ax_comp.tick_params(axis="both", length=2.5, width=0.5, pad=2.0)
    ax_comp.set_xlabel("Illustrative genomic locus (TAD scale)", fontsize=6.8, color=BLACK, labelpad=2.5)
    fig.text(0.015, 0.166, "Comp.", fontsize=6.4, fontweight="bold", color=BLACK, ha="left", va="center", rotation=90)

    # ------------------------------------------------------------------
    # PANEL (b): Cohesin loop extrusion vs. cohesin depletion
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.502, 0.030, 0.486, 0.890))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)

    # --- Top Card: Wild-type loop extrusion ---
    _draw_rounded_card(ax_b, 1.0, 51.5, 98.0, 47.0, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.65, radius=2.2)
    _draw_rounded_card(ax_b, 2.2, 88.5, 95.6, 8.8, facecolor=BLUE_BG, edgecolor="none", lw=0.0, radius=1.5, zorder=2)
    t_wt = ax_b.text(
        50.0,
        92.9,
        "Wild-type: active cohesin loop extrusion " + _cite(23, 31, 32, 67),
        fontsize=6.9,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=4,
    )
    t_wt._bg_color = BLUE_BG

    # Stage 1 (left): Extrusion & WAPL release
    ax_b.plot((4.5, 17.0), (61.0, 61.0), color=GREY_DARK, lw=1.4, zorder=3)
    ax_b.plot((25.0, 41.0), (61.0, 61.0), color=GREY_DARK, lw=1.4, zorder=3)
    theta1 = np.linspace(-0.22 * np.pi, 1.22 * np.pi, 100)
    lx1 = 21.0 + 7.8 * np.cos(theta1)
    ly1 = 70.5 + 9.0 * np.sin(theta1)
    ax_b.plot(lx1, ly1, color=BLUE, lw=1.6, zorder=3)
    i_first = 0
    i_last = len(lx1) - 1
    ax_b.plot((17.0, lx1[i_last]), (61.0, ly1[i_last]), color=BLUE, lw=1.6, zorder=3)
    ax_b.plot((25.0, lx1[i_first]), (61.0, ly1[i_first]), color=BLUE, lw=1.6, zorder=3)

    _draw_cohesin_ring(ax_b, 21.0, 62.0, rx=5.2, ry=2.6, lw=2.0)

    # Small inward DNA-pull arrows
    ax_b.annotate(
        "",
        xy=(15.8, 63.2),
        xytext=(9.8, 63.2),
        arrowprops=dict(arrowstyle="->", color=BLUE_TXT, lw=0.9),
        zorder=7,
    )
    ax_b.annotate(
        "",
        xy=(26.2, 63.2),
        xytext=(32.2, 63.2),
        arrowprops=dict(arrowstyle="->", color=BLUE_TXT, lw=0.9),
        zorder=7,
    )

    # WAPL release badge & dashed arrow from cohesin ring
    wapl_badge = mpatches.FancyBboxPatch(
        (30.0, 74.5),
        12.5,
        5.8,
        boxstyle="round,pad=0.0,rounding_size=1.2",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        lw=0.8,
        zorder=6,
    )
    ax_b.add_patch(wapl_badge)
    t_wapl = ax_b.text(
        36.25, 77.4, "WAPL", fontsize=6.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=7
    )
    t_wapl._bg_color = ORANGE_BG
    ax_b.annotate(
        "",
        xy=(34.8, 74.0),
        xytext=(25.8, 64.5),
        arrowprops=dict(arrowstyle="->", color=ORANGE_TXT, lw=0.85, linestyle="--"),
        zorder=6,
    )

    ax_b.text(21.0, 83.8, "Growing loop", fontsize=6.3, color=BLUE_TXT, fontweight="bold", ha="center", va="center")
    ax_b.text(10.5, 55.6, "Cohesin", fontsize=6.2, color=BLUE_TXT, fontweight="bold", ha="center", va="center")
    ax_b.text(32.5, 55.6, "Release " + _cite(31, 32), fontsize=6.1, color=ORANGE_TXT, ha="center", va="center")

    # Center arrow between Stage 1 and Stage 2
    ax_b.annotate(
        "",
        xy=(53.8, 70.0),
        xytext=(44.2, 70.0),
        arrowprops=dict(arrowstyle="-|>", color=GREY_DARK, lw=1.2, mutation_scale=10),
        zorder=5,
    )
    ax_b.text(49.0, 74.8, "Extrude", fontsize=6.0, color=GREY_DARK, ha="center", va="center")

    # Stage 2 (right): Stalled at convergent CTCF
    ax_b.plot((56.0, 68.5), (61.0, 61.0), color=GREY_DARK, lw=1.4, zorder=3)
    ax_b.plot((81.5, 94.5), (61.0, 61.0), color=GREY_DARK, lw=1.4, zorder=3)
    theta2 = np.linspace(-0.24 * np.pi, 1.24 * np.pi, 120)
    lx2 = 75.0 + 11.2 * np.cos(theta2)
    ly2 = 73.2 + 11.4 * np.sin(theta2)
    ax_b.plot(lx2, ly2, color=BLUE, lw=1.7, zorder=3)
    i2_first = 0
    i2_last = len(lx2) - 1
    ax_b.plot((68.5, lx2[i2_last]), (61.0, ly2[i2_last]), color=BLUE, lw=1.7, zorder=3)
    ax_b.plot((81.5, lx2[i2_first]), (61.0, ly2[i2_first]), color=BLUE, lw=1.7, zorder=3)

    _draw_cohesin_ring(ax_b, 75.0, 62.0, rx=5.4, ry=2.6, lw=2.0)
    _draw_ctcf_chevron(ax_b, 66.8, 61.0, 1, width=4.2, height=4.4, color=BLUE, lw=0.6)
    _draw_ctcf_chevron(ax_b, 83.2, 61.0, -1, width=4.2, height=4.4, color=RED, lw=0.6)

    ax_b.text(75.0, 74.5, "Anchored\nTAD loop", fontsize=6.3, fontweight="bold", color=BLUE_TXT, ha="center", va="center")
    ax_b.text(74.8, 55.6, "Stalled at convergent CTCF " + _cite(23, 67), fontsize=6.05, color=BLACK, ha="center", va="center")

    # --- Bottom Card: Cohesin depletion ---
    _draw_rounded_card(ax_b, 1.0, 1.5, 98.0, 47.0, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.65, radius=2.2)
    _draw_rounded_card(ax_b, 2.2, 38.5, 95.6, 8.8, facecolor=RED_BG, edgecolor="none", lw=0.0, radius=1.5, zorder=2)
    t_dep = ax_b.text(
        50.0,
        42.9,
        "Cohesin depletion: loops lost, compartments intact " + _cite(27, 28),
        fontsize=6.9,
        fontweight="bold",
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=4,
    )
    t_dep._bg_color = RED_BG

    # Left side of bottom card: Polymer segregation into A and B without loops
    halo_a = mpatches.Ellipse((18.0, 25.0), 23.0, 16.5, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.7, ls="--", zorder=2)
    halo_b = mpatches.Ellipse((44.5, 25.0), 23.0, 16.5, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.7, ls="--", zorder=2)
    ax_b.add_patch(halo_a)
    ax_b.add_patch(halo_b)

    # Wavy unlooped chromatin in A cluster (BLUE)
    xa1 = np.linspace(9.5, 26.5, 60)
    ya1 = 27.6 + 2.2 * np.sin((xa1 - 9.5) * 0.56)
    ya2 = 21.6 + 1.9 * np.cos((xa1 - 9.5) * 0.52)
    ax_b.plot(xa1, ya1, color=BLUE, lw=1.4, zorder=4)
    ax_b.plot(xa1, ya2, color=BLUE, lw=1.4, zorder=4)

    # Linker cleanly connecting A halo to B halo
    ax_b.plot((29.5, 33.0), (25.0, 25.0), color=GREY_DARK, lw=1.1, ls=":", zorder=3)

    # Wavy unlooped chromatin in B cluster (ORANGE)
    xb1 = np.linspace(36.0, 53.0, 60)
    yb1 = 27.6 + 2.2 * np.sin((xb1 - 36.0) * 0.58)
    yb2 = 21.6 + 1.9 * np.cos((xb1 - 36.0) * 0.50)
    ax_b.plot(xb1, yb1, color=ORANGE, lw=1.4, zorder=4)
    ax_b.plot(xb1, yb2, color=ORANGE, lw=1.4, zorder=4)

    # Unbound CTCF motifs (no cohesin stalled)
    _draw_ctcf_chevron(ax_b, 13.8, 28.0, 1, width=3.0, height=3.2, color=BLUE, lw=0.45)
    _draw_ctcf_chevron(ax_b, 22.5, 21.8, -1, width=3.0, height=3.2, color=RED, lw=0.45)
    _draw_ctcf_chevron(ax_b, 40.5, 27.8, 1, width=3.0, height=3.2, color=BLUE, lw=0.45)
    _draw_ctcf_chevron(ax_b, 49.0, 21.8, -1, width=3.0, height=3.2, color=RED, lw=0.45)

    t_ha = ax_b.text(18.0, 34.0, "A–A active", fontsize=6.2, fontweight="bold", color=BLUE_TXT, ha="center", va="bottom", zorder=5)
    t_hb = ax_b.text(44.5, 34.0, "B–B inactive", fontsize=6.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="bottom", zorder=5)
    t_ha._bg_color = "#FAFAFA"
    t_hb._bg_color = "#FAFAFA"

    ax_b.text(
        31.2,
        8.2,
        "No cohesin rings or CTCF loops;\nA/B segregation persists",
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # Right side of bottom card: Mini Hi-C triangle after cohesin depletion
    ax_mini = fig.add_axes((0.805, 0.145, 0.165, 0.210))
    ax_mini.axis("off")
    ax_mini.set_xlim(-1.0, 65.0)
    ax_mini.set_ylim(-1.0, 40.0)

    mat_dep = _build_hic_matrix(n_bins, boundaries, comp_sign, with_tads=False, rng=rng)
    _plot_rotated_hic(ax_mini, mat_dep, hic_cmap, vmax=0.90)
    ax_mini.text(32.0, 35.8, "−Cohesin Hi-C", fontsize=6.2, fontweight="bold", color=RED_TXT, ha="center", va="center")

    ax_b.text(
        79.2,
        8.2,
        "TADs/loops abolished;\ncheckerboard sharper",
        fontsize=6.1,
        color=GREY_DARK,
        ha="center",
        va="center",
        zorder=5,
    )

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig48_1_loop_extrusion_domains")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Render Figure 48.1.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()