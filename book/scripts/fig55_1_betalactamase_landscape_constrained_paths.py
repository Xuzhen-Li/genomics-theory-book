# FILE: fig55_1_betalactamase_landscape_constrained_paths.py
"""Figure 55.1: Five-mutation beta-lactamase fitness landscape and sign epistasis.

Illustrative schematic drawn from Chapter 55 theory and cited literature
(refs 19, 22, 27; not raw empirical measurements).
"""

import argparse
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.font_manager as mfm
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt


MM = 1.0 / 25.4
FIG_W = 160.0 * MM
FIG_H = 84.0 * MM

BLUE = "#1F72AE"
BLUE_DARK = "#155585"
BLUE_BG = "#DEE4F0"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
ORANGE_BG = "#FDF3E7"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
GREEN_BG = "#EDF8F4"
RED = "#CC312C"
RED_DARK = "#B0201C"
RED_BG = "#F6DEDE"
PURPLE = "#595594"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
GREY_BG = "#F2F2F2"
INK = "#1A1A1A"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _configure_style():
    available = {f.name for f in mfm.fontManager.ttflist}
    math_base = (
        "Liberation Sans" if "Liberation Sans" in available else "DejaVu Sans"
    )
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "mathtext.fontset": "custom",
            "mathtext.rm": math_base,
            "mathtext.it": f"{math_base}:italic",
            "mathtext.bf": f"{math_base}:bold",
            "mathtext.bfit": f"{math_base}:italic:bold",
            "font.size": 7.0,
            "axes.titlesize": 8.0,
            "axes.labelsize": 8.0,
            "xtick.labelsize": 7.0,
            "ytick.labelsize": 7.0,
            "legend.fontsize": 6.4,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "figure.dpi": 300,
            "savefig.dpi": 300,
            "svg.fonttype": "none",
        }
    )


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (r * a + (1.0 - a), g * a + (1.0 - a), b * a + (1.0 - a))


def _relative_luminance(rgb):
    r, g, b = rgb

    def _lin(val):
        return val / 12.92 if val <= 0.04045 else ((val + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(rgb_a, rgb_b):
    lum_a = _relative_luminance(rgb_a)
    lum_b = _relative_luminance(rgb_b)
    hi = max(lum_a, lum_b)
    lo = min(lum_a, lum_b)
    return (hi + 0.05) / (lo + 0.05)


def _enclosing_patch(txt, renderer):
    ax = txt.axes
    if ax is None:
        return None
    tb = txt.get_window_extent(renderer=renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    txt_z = txt.get_zorder()
    ordered_patches = sorted(
        ax.patches, key=lambda p: p.get_zorder(), reverse=True
    )
    for patch in ordered_patches:
        if not patch.get_visible():
            continue
        if patch.get_zorder() > txt_z:
            continue
        fc = patch.get_facecolor()
        _, _, _, alpha = mcolors.to_rgba(fc)
        if alpha <= 0.01:
            continue
        if patch.contains_point((cx, cy)):
            return patch
    return None


def _effective_bg_rgb(txt, renderer):
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None and bbox_patch.get_visible():
        fc = bbox_patch.get_facecolor()
        _, _, _, alpha = mcolors.to_rgba(fc)
        if alpha > 0.01:
            return _blend_over_white(mcolors.to_rgba(fc))
    patch = _enclosing_patch(txt, renderer)
    if patch is not None:
        return _blend_over_white(mcolors.to_rgba(patch.get_facecolor()))
    ax = txt.axes
    if ax is not None:
        ax_fc = ax.get_facecolor()
        _, _, _, ax_alpha = mcolors.to_rgba(ax_fc)
        if ax_alpha > 0.01:
            return _blend_over_white(mcolors.to_rgba(ax_fc))
    return (1.0, 1.0, 1.0)


def _collect_visible_texts(fig, renderer):
    entries = []
    seen = set()

    def _add(txt, is_inner_annot):
        if id(txt) in seen:
            return
        if not txt.get_visible():
            return
        raw = txt.get_text()
        if raw is None or raw.strip() == "":
            return
        seen.add(id(txt))
        entries.append((txt, is_inner_annot))

    for txt in fig.texts:
        _add(txt, False)

    for ax in fig.axes:
        is_data_ax = bool(ax.axison)
        for txt in ax.texts:
            _add(txt, is_data_ax)
        _add(ax.title, False)
        _add(ax._left_title, False)
        _add(ax._right_title, False)
        _add(ax.xaxis.label, False)
        _add(ax.yaxis.label, False)
        if ax.axison:
            xlo, xhi = ax.get_xlim()
            if xlo > xhi:
                xlo, xhi = xhi, xlo
            ylo, yhi = ax.get_ylim()
            if ylo > yhi:
                ylo, yhi = yhi, ylo
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                if xlo - 1e-9 <= loc <= xhi + 1e-9:
                    _add(tick.label1, False)
                    _add(tick.label2, False)
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                if ylo - 1e-9 <= loc <= yhi + 1e-9:
                    _add(tick.label1, False)
                    _add(tick.label2, False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add(txt, False)
            _add(leg.get_title(), False)

    return entries


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, box fit, and overlaps; save PNG + SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w_px = fig.bbox.width
    fig_h_px = fig.bbox.height
    errors = []

    entries = _collect_visible_texts(fig, renderer)
    boxes = []

    for txt, is_inner_annot in entries:
        label_repr = repr(txt.get_text().replace("\n", " / "))
        fsize = float(txt.get_fontsize())
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fsize:.2f}): {label_repr}")

        fg_rgb = _blend_over_white(mcolors.to_rgba(txt.get_color()))
        bg_rgb = _effective_bg_rgb(txt, renderer)
        ratio = _contrast_ratio(fg_rgb, bg_rgb)
        if ratio < 4.5 - 1e-6:
            errors.append(
                f"Low WCAG contrast ({ratio:.2f} < 4.5): {label_repr}"
            )

        tb = txt.get_window_extent(renderer=renderer)
        if (
            tb.x0 < 2.0
            or tb.y0 < 2.0
            or tb.x1 > fig_w_px - 2.0
            or tb.y1 > fig_h_px - 2.0
        ):
            errors.append(
                f"Out of figure bounds (margin < 2 px): {label_repr} "
                f"box=({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                f"fig=({fig_w_px:.1f},{fig_h_px:.1f})"
            )

        if is_inner_annot and txt.axes is not None:
            ab = txt.axes.get_window_extent(renderer=renderer)
            if (
                tb.x0 < ab.x0 - 0.5
                or tb.x1 > ab.x1 + 0.5
                or tb.y0 < ab.y0 - 0.5
                or tb.y1 > ab.y1 + 0.5
            ):
                errors.append(
                    f"Annotation crosses axes frame: {label_repr} "
                    f"box=({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                    f"ax=({ab.x0:.1f},{ab.y0:.1f},{ab.x1:.1f},{ab.y1:.1f})"
                )

        enc_patch = _enclosing_patch(txt, renderer)
        if isinstance(enc_patch, mpatches.FancyBboxPatch):
            pb = enc_patch.get_window_extent(renderer=renderer)
            if (
                tb.x0 < pb.x0 + 3.0
                or tb.x1 > pb.x1 - 3.0
                or tb.y0 < pb.y0 + 2.0
                or tb.y1 > pb.y1 - 2.0
            ):
                errors.append(
                    f"Text too close to / overflows rounded box: {label_repr} "
                    f"text=({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                    f"patch=({pb.x0:.1f},{pb.y0:.1f},{pb.x1:.1f},{pb.y1:.1f})"
                )

        boxes.append((label_repr, tb))

    count = len(boxes)
    for i in range(count):
        lbl_a, box_a = boxes[i]
        for j in range(i + 1, count):
            lbl_b, box_b = boxes[j]
            ox = min(box_a.x1, box_b.x1) - max(box_a.x0, box_b.x0)
            oy = min(box_a.y1, box_b.y1) - max(box_a.y0, box_b.y0)
            if ox > 0.0 and oy > 0.0:
                errors.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {lbl_a} vs {lbl_b}"
                )

    if errors:
        raise RuntimeError(
            "Figure validation failed:\n" + "\n".join(errors)
        )

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _draw_rounded_box(
    ax, cx, cy, w, h, fc, ec, lw=0.8, ls="-", pad=0.06, zorder=3
):
    patch = mpatches.FancyBboxPatch(
        (cx - 0.5 * w, cy - 0.5 * h),
        w,
        h,
        boxstyle=f"round,pad={pad},rounding_size=0.18",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def build_figure():
    _configure_style()
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor="white")

    # Aligned panel letters and panel titles
    fig.text(
        0.012,
        0.935,
        "a",
        fontsize=10.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=INK,
    )
    fig.text(
        0.506,
        0.935,
        "b",
        fontsize=10.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=INK,
    )
    fig.text(
        0.302,
        0.915,
        f"Five-mutation \u03b2-lactamase landscape {_cite(19, 22)}",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )
    fig.text(
        0.752,
        0.915,
        f"Sign epistasis in TEM-1 under cefotaxime {_cite(27)}",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )

    # ------------------------------------------------------------------
    # Panel (a) top: Five-mutation beta-lactamase landscape schematic
    # ------------------------------------------------------------------
    ax_a1 = fig.add_axes((0.115, 0.36, 0.372, 0.525))
    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)

    for step in (1, 2, 3, 4):
        ax_a1.axvline(
            step, color="#EAEAEA", linewidth=0.55, linestyle="-", zorder=1
        )

    # Representative nodes across mutational steps 0..5 (illustrative heights)
    nodes = {
        "n0": (0.0, 0.07),
        "n1a": (1.0, 0.28),
        "n1b": (1.0, 0.17),
        "n1c": (1.0, 0.02),
        "n2a": (2.0, 0.50),
        "n2b": (2.0, 0.36),
        "n2c": (2.0, 0.13),
        "n3a": (3.0, 0.70),
        "n3b": (3.0, 0.55),
        "n3c": (3.0, 0.28),
        "n4a": (4.0, 0.87),
        "n4b": (4.0, 0.73),
        "n4c": (4.0, 0.45),
        "n5": (5.0, 1.00),
    }

    blocked_edges = (
        ("n0", "n1c"),
        ("n1b", "n2c"),
        ("n2b", "n3c"),
        ("n3b", "n4c"),
    )
    continuation_blocked = (
        ("n1c", "n2c"),
        ("n2c", "n3c"),
        ("n3c", "n4c"),
        ("n4c", "n5"),
        ("n1c", "n2b"),
        ("n2c", "n3b"),
    )

    for src, dst in continuation_blocked:
        x0, y0 = nodes[src]
        x1, y1 = nodes[dst]
        ax_a1.plot(
            (x0, x1),
            (y0, y1),
            color=GREY_BAND,
            linewidth=0.75,
            linestyle=":",
            zorder=2,
        )

    for src, dst in blocked_edges:
        x0, y0 = nodes[src]
        x1, y1 = nodes[dst]
        ax_a1.plot(
            (x0, x1),
            (y0, y1),
            color=RED,
            linewidth=1.05,
            linestyle="--",
            alpha=0.85,
            zorder=3,
        )
        mx = 0.5 * (x0 + x1)
        my = 0.5 * (y0 + y1)
        ax_a1.scatter(
            (mx,),
            (my,),
            marker="x",
            s=18.0,
            color=RED_DARK,
            linewidths=1.1,
            zorder=5,
        )

    accessible_edges = (
        ("n0", "n1a"),
        ("n1a", "n2a"),
        ("n2a", "n3a"),
        ("n3a", "n4a"),
        ("n4a", "n5"),
        ("n0", "n1b"),
        ("n1b", "n2b"),
        ("n2b", "n3b"),
        ("n3b", "n4b"),
        ("n4b", "n5"),
        ("n1a", "n2b"),
        ("n2a", "n3b"),
        ("n3a", "n4b"),
    )
    for src, dst in accessible_edges:
        x0, y0 = nodes[src]
        x1, y1 = nodes[dst]
        ax_a1.plot(
            (x0, x1),
            (y0, y1),
            color=BLUE,
            linewidth=1.35,
            linestyle="-",
            zorder=4,
        )

    acc_keys = ("n1a", "n1b", "n2a", "n2b", "n3a", "n3b", "n4a", "n4b")
    val_keys = ("n1c", "n2c", "n3c", "n4c")
    ax_a1.scatter(
        tuple(nodes[k][idx] for k in acc_keys for idx in (0,)),
        tuple(nodes[k][idx] for k in acc_keys for idx in (1,)),
        s=20.0,
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidths=0.9,
        zorder=6,
    )
    ax_a1.scatter(
        tuple(nodes[k][idx] for k in val_keys for idx in (0,)),
        tuple(nodes[k][idx] for k in val_keys for idx in (1,)),
        s=18.0,
        facecolor=RED_BG,
        edgecolor=RED,
        linewidths=0.85,
        zorder=6,
    )
    wx, wy = nodes["n0"]
    ax_a1.scatter(
        (wx,),
        (wy,),
        s=28.0,
        facecolor="white",
        edgecolor=INK,
        linewidths=1.0,
        zorder=7,
    )
    px, py = nodes["n5"]
    ax_a1.scatter(
        (px,),
        (py,),
        s=34.0,
        facecolor=BLUE,
        edgecolor=INK,
        linewidths=0.9,
        zorder=7,
    )

    ax_a1.plot((0.08, 0.55), (1.06, 1.06), color=BLUE, lw=1.4, zorder=6)
    ax_a1.text(
        0.65,
        1.06,
        "Accessible (monotonic)",
        fontsize=6.3,
        color=BLUE_DARK,
        va="center",
        ha="left",
        zorder=7,
    )
    ax_a1.plot(
        (0.08, 0.55), (0.91, 0.91), color=RED, lw=1.1, ls="--", zorder=6
    )
    ax_a1.scatter(
        (0.315,),
        (0.91,),
        marker="x",
        s=16.0,
        color=RED_DARK,
        linewidths=1.0,
        zorder=7,
    )
    ax_a1.text(
        0.65,
        0.91,
        "Blocked (non-increasing)",
        fontsize=6.3,
        color=RED_DARK,
        va="center",
        ha="left",
        zorder=7,
    )

    ax_a1.text(
        5.12,
        -0.06,
        "4 of 5 mutations fail to raise\nresistance in some combinations",
        fontsize=6.1,
        color=GREY_DARK,
        va="bottom",
        ha="right",
        zorder=7,
    )

    ax_a1.set_xlim(-0.35, 5.32)
    ax_a1.set_ylim(-0.12, 1.18)
    ax_a1.set_xticks((0, 1, 2, 3, 4, 5))
    ax_a1.set_yticks((0.07, 1.00))
    ax_a1.set_yticklabels(("WT", "~100,000x"))
    ax_a1.set_xlabel("Number of mutations", fontsize=7.5, labelpad=3.0)
    ax_a1.set_ylabel("Resistance (schematic)", fontsize=7.5, labelpad=3.0)

    # ------------------------------------------------------------------
    # Panel (a) bottom: Flush-aligned proportion bar (18 vs 102 of 120)
    # ------------------------------------------------------------------
    ax_a2 = fig.add_axes((0.115, 0.045, 0.372, 0.195))
    ax_a2.axis("off")
    ax_a2.set_xlim(0.0, 120.0)
    ax_a2.set_ylim(0.0, 3.2)

    ax_a2.text(
        0.0,
        2.95,
        f"Darwinian accessibility across 5! = 120 paths {_cite(22)}",
        fontsize=6.6,
        fontweight="bold",
        color=INK,
        va="top",
        ha="left",
    )

    bar_y = 1.15
    bar_h = 0.95
    ax_a2.add_patch(
        mpatches.Rectangle(
            (0.0, bar_y),
            18.0,
            bar_h,
            facecolor=BLUE,
            edgecolor=INK,
            linewidth=0.5,
            zorder=2,
        )
    )
    ax_a2.add_patch(
        mpatches.Rectangle(
            (18.0, bar_y),
            102.0,
            bar_h,
            facecolor=RED,
            edgecolor=INK,
            linewidth=0.5,
            zorder=2,
        )
    )

    ax_a2.text(
        69.0,
        bar_y + 0.5 * bar_h,
        "102 of 120 inaccessible (85%)",
        fontsize=6.5,
        fontweight="bold",
        color="white",
        va="center",
        ha="center",
        zorder=4,
    )

    ax_a2.plot((9.0, 9.0), (bar_y, 0.72), color=BLUE_DARK, lw=0.75, zorder=3)
    ax_a2.text(
        0.0,
        0.18,
        "18 accessible (15%)",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_DARK,
        va="bottom",
        ha="left",
        zorder=4,
    )

    # ------------------------------------------------------------------
    # Panel (b): Sign epistasis constraining TEM-1 order under cefotaxime
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.045, 0.470, 0.840))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 9.5)

    # Subtle vertical resistance guide arrow on left side of schematic
    ax_b.annotate(
        "",
        xy=(0.45, 8.95),
        xytext=(0.45, 2.75),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.45,head_width=0.22",
            color=GREY_TXT,
            lw=0.85,
        ),
        zorder=2,
    )
    ax_b.text(
        0.14,
        5.85,
        "Cefotaxime resistance (schematic)",
        fontsize=6.3,
        color=GREY_DARK,
        rotation=90,
        va="center",
        ha="center",
    )

    # WT origin box
    _draw_rounded_box(
        ax_b, 1.38, 5.85, 1.18, 1.12, "white", INK, lw=0.85, zorder=3
    )
    ax_b.text(
        1.38,
        5.85,
        "TEM-1\nWT",
        fontsize=6.6,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Upper canonical 3-mutation fixed-order route (BLUE)
    _draw_rounded_box(
        ax_b, 3.98, 8.10, 2.52, 1.18, BLUE_BG, BLUE, lw=0.95, zorder=3
    )
    ax_b.text(
        3.98,
        8.10,
        "Gly238Ser\n(canonical start)",
        fontsize=6.3,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_b, 8.12, 8.10, 3.24, 1.38, BLUE, BLUE_DARK, lw=0.95, zorder=3
    )
    ax_b.text(
        8.12,
        8.10,
        "Higher peak\nFixed 3-mutation order\n(most lines)",
        fontsize=6.15,
        fontweight="bold",
        color="white",
        va="center",
        ha="center",
        zorder=5,
    )

    # Lower deviating initial substitution route (ORANGE)
    _draw_rounded_box(
        ax_b, 3.98, 3.55, 2.52, 1.18, ORANGE_BG, ORANGE, lw=0.95, zorder=3
    )
    ax_b.text(
        3.98,
        3.55,
        "Arg164Ser\n(deviating start)",
        fontsize=6.3,
        fontweight="bold",
        color=ORANGE_TXT,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_b, 8.12, 3.55, 3.24, 1.18, ORANGE_BG, ORANGE, lw=0.95, zorder=3
    )
    ax_b.text(
        8.12,
        3.55,
        "Lower local peak\n(contingent path)",
        fontsize=6.3,
        fontweight="bold",
        color=ORANGE_TXT,
        va="center",
        ha="center",
        zorder=5,
    )

    # Incompatible double-mutant valley box in middle (RED)
    _draw_rounded_box(
        ax_b,
        6.10,
        5.82,
        4.10,
        1.22,
        RED_BG,
        RED,
        lw=0.95,
        ls="--",
        zorder=3,
    )
    ax_b.text(
        6.10,
        5.82,
        "Gly238Ser + Arg164Ser\nNegative sign epistasis",
        fontsize=6.3,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Arrows: WT -> canonical & deviating routes
    ax_b.annotate(
        "",
        xy=(2.66, 7.98),
        xytext=(2.02, 6.24),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=BLUE,
            lw=1.3,
            connectionstyle="arc3,rad=-0.12",
        ),
        zorder=4,
    )
    ax_b.annotate(
        "",
        xy=(2.66, 3.68),
        xytext=(2.02, 5.46),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=ORANGE,
            lw=1.3,
            connectionstyle="arc3,rad=0.12",
        ),
        zorder=4,
    )

    # Arrows: Step 1 -> Peaks
    ax_b.annotate(
        "",
        xy=(6.44, 8.10),
        xytext=(5.32, 8.10),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=BLUE,
            lw=1.3,
        ),
        zorder=4,
    )
    ax_b.text(
        5.88,
        8.96,
        "+2 steps",
        fontsize=6.1,
        color=BLUE_DARK,
        va="bottom",
        ha="center",
        zorder=5,
    )

    ax_b.annotate(
        "",
        xy=(6.44, 3.55),
        xytext=(5.32, 3.55),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=ORANGE,
            lw=1.3,
        ),
        zorder=4,
    )

    # Blocked dashed red arrows into negative sign epistasis valley
    ax_b.annotate(
        "",
        xy=(5.06, 6.50),
        xytext=(4.36, 7.45),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.38,head_width=0.20",
            color=RED,
            lw=1.05,
            ls="--",
        ),
        zorder=4,
    )
    ax_b.scatter(
        (4.71,), (6.98,), marker="x", s=22.0, color=RED_DARK, lw=1.2, zorder=6
    )

    ax_b.annotate(
        "",
        xy=(5.06, 5.14),
        xytext=(4.36, 4.20),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.38,head_width=0.20",
            color=RED,
            lw=1.05,
            ls="--",
        ),
        zorder=4,
    )
    ax_b.scatter(
        (4.71,), (4.67,), marker="x", s=22.0, color=RED_DARK, lw=1.2, zorder=6
    )

    # Bottom conceptual summary strip
    _draw_rounded_box(
        ax_b,
        5.05,
        1.14,
        9.48,
        1.86,
        GREY_BG,
        GREY_BAND,
        lw=0.75,
        pad=0.05,
        zorder=2,
    )
    ax_b.text(
        0.58,
        1.72,
        "Sign epistasis constrains mutational order",
        fontsize=6.6,
        fontweight="bold",
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b.text(
        0.58,
        0.82,
        "A mutation's fitness sign (+ or \u2212) depends on genetic background,\n"
        f"making trajectories contingent on initial steps {_cite(27)}.",
        fontsize=6.15,
        color=GREY_DARK,
        va="center",
        ha="left",
        zorder=5,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 55.1 (beta-lactamase fitness landscape)."
    )
    parser.add_argument(
        "out_dir",
        nargs="?",
        default=".",
        help="Output directory for PNG and SVG files.",
    )
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    out_stem = os.path.join(
        args.out_dir, "fig55_1_betalactamase_landscape_constrained_paths"
    )
    fig = build_figure()
    check_and_save(fig, out_stem)


if __name__ == "__main__":
    main()