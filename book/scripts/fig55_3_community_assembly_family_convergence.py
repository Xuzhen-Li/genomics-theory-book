# FILE: fig55_3_community_assembly_family_convergence.py
"""Figure 55.3: Laboratory microbial community assembly and family-level convergence.

Illustrative schematic and summary drawn from Chapter 55 theory and cited
literature (refs 40, 44, 45, 47; not raw empirical measurements).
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
FIG_H = 86.0 * MM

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
PURPLE_DARK = "#403C75"
PURPLE_BG = "#EEEFF8"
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
    ax, cx, cy, w, h, fc, ec, lw=0.8, ls="-", pad=0.05, rsize=0.18, zorder=3
):
    patch = mpatches.FancyBboxPatch(
        (cx - 0.5 * w, cy - 0.5 * h),
        w,
        h,
        boxstyle=f"round,pad={pad},rounding_size={rsize}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_stacked_strip(ax, x0, y0, total_w, h, segments, zorder=4):
    """Draw a stylized horizontal stacked bar icon from (frac, color) pairs."""
    cur_x = x0
    for frac, color in segments:
        seg_w = total_w * frac
        ax.add_patch(
            mpatches.Rectangle(
                (cur_x, y0),
                seg_w,
                h,
                facecolor=color,
                edgecolor="white",
                linewidth=0.35,
                zorder=zorder,
            )
        )
        cur_x += seg_w
    ax.add_patch(
        mpatches.Rectangle(
            (x0, y0),
            total_w,
            h,
            facecolor="none",
            edgecolor=GREY_DARK,
            linewidth=0.45,
            zorder=zorder + 1,
        )
    )


def build_figure():
    _configure_style()
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor="white")

    # Aligned panel letters and panel titles (generous spacing for both fonts)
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
        0.268,
        0.916,
        f"Family-level convergence vs multistability {_cite(40, 45)}",
        fontsize=7.0,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )
    fig.text(
        0.754,
        0.916,
        f"Bottom-up assembly prediction {_cite(44, 47)}",
        fontsize=7.0,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )

    # ------------------------------------------------------------------
    # Panel (a): Single-carbon-source convergence vs taxonomic divergence
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.020, 0.040, 0.474, 0.850))
    ax_a.axis("off")
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 9.8)

    # Left card: Distinct initial soil/plant inocula (illustrative profiles)
    _draw_rounded_box(
        ax_a, 1.08, 6.46, 1.98, 5.14, GREY_BG, GREY_BAND, lw=0.8, zorder=2
    )
    ax_a.text(
        1.08,
        8.66,
        "Distinct\ninocula",
        fontsize=6.05,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_a.text(
        1.08,
        7.80,
        "Soil & plant\n100s-1,000s\nvariants",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    inocula_profiles = (
        (6.58, ((0.52, BLUE), (0.28, ORANGE), (0.20, GREEN))),
        (5.74, ((0.18, PURPLE), (0.50, GREEN), (0.32, RED))),
        (4.90, ((0.44, ORANGE), (0.34, PURPLE), (0.22, BLUE))),
    )
    for y_pos, segs in inocula_profiles:
        _draw_stacked_strip(ax_a, 0.28, y_pos, 1.60, 0.42, segs, zorder=4)

    ax_a.text(
        1.08,
        4.32,
        "Illustrative\nstarting mix",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Center passage box: Low single carbon + cross-feeding (generous width)
    _draw_rounded_box(
        ax_a, 3.55, 6.46, 2.18, 2.40, "white", INK, lw=0.85, zorder=3
    )
    ax_a.text(
        3.55,
        6.46,
        "Passaged in\nlow single\ncarbon +\ncross-feeding",
        fontsize=6.0,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Arrow from inocula to passage box
    ax_a.annotate(
        "",
        xy=(2.42, 6.46),
        xytext=(2.11, 6.46),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.28,head_width=0.14",
            color=GREY_DARK,
            lw=1.1,
        ),
        zorder=4,
    )

    # Branching arrows from passage box to upper & lower outcome cards
    ax_a.annotate(
        "",
        xy=(5.12, 7.90),
        xytext=(4.70, 6.94),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.30,head_width=0.15",
            color=BLUE,
            lw=1.2,
            connectionstyle="arc3,rad=-0.12",
        ),
        zorder=4,
    )
    ax_a.annotate(
        "",
        xy=(5.12, 5.04),
        xytext=(4.70, 5.98),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.30,head_width=0.15",
            color=ORANGE,
            lw=1.2,
            connectionstyle="arc3,rad=0.12",
        ),
        zorder=4,
    )

    # Upper right card: Family-level metabolic convergence (BLUE)
    _draw_rounded_box(
        ax_a, 7.52, 8.06, 4.66, 2.98, BLUE_BG, BLUE, lw=0.95, zorder=2
    )
    ax_a.text(
        7.52,
        9.08,
        f"Family-level metabolic\nconvergence {_cite(40, 45)}",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )
    conv_segs = ((0.58, BLUE), (0.42, GREEN))
    for y_pos in (8.24, 7.86, 7.48):
        _draw_stacked_strip(ax_a, 5.72, y_pos, 3.60, 0.25, conv_segs, zorder=4)
    ax_a.text(
        7.52,
        6.98,
        "Coarse phylogenetic ratios\nmatch resource partitioning",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Lower right card: Taxonomic divergence via multistability (ORANGE)
    _draw_rounded_box(
        ax_a, 7.52, 4.78, 4.66, 2.98, ORANGE_BG, ORANGE, lw=0.95, zorder=2
    )
    ax_a.text(
        7.52,
        5.92,
        f"Taxonomic divergence {_cite(45)}",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        va="center",
        ha="center",
        zorder=5,
    )
    div_rows = (
        (
            5.16,
            (
                (0.38, "#1F72AE"),
                (0.20, "#6BA3D6"),
                (0.28, "#119B76"),
                (0.14, "#74C7AF"),
            ),
        ),
        (
            4.72,
            (
                (0.16, "#1F72AE"),
                (0.42, "#595594"),
                (0.12, "#119B76"),
                (0.30, "#F77E12"),
            ),
        ),
        (
            4.28,
            (
                (0.46, "#6BA3D6"),
                (0.12, "#CC312C"),
                (0.34, "#74C7AF"),
                (0.08, "#F77E12"),
            ),
        ),
    )
    for y_pos, segs in div_rows:
        _draw_stacked_strip(ax_a, 5.72, y_pos, 3.60, 0.27, segs, zorder=4)
    ax_a.text(
        7.52,
        3.72,
        "Multistability drives divergence\nacross replicate glucose habitats",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Bottom takeaway strip in Panel (a), height-aligned with Panel (b) bottom box
    _draw_rounded_box(
        ax_a,
        5.00,
        1.48,
        9.72,
        2.70,
        GREY_BG,
        GREY_BAND,
        lw=0.75,
        pad=0.05,
        zorder=2,
    )
    ax_a.text(
        0.38,
        2.50,
        "Convergence depends on environment & spatial scale",
        fontsize=6.15,
        fontweight="bold",
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_a.text(
        0.38,
        1.72,
        "\u2022 Communities converge to experimental conditions,\n"
        + "   not initial inocula "
        + _cite(40)
        + ".",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_a.text(
        0.38,
        0.70,
        "\u2022 Multistability yields alternative functional states in\n"
        + "   closed ecosystems, though not in metacommunities "
        + _cite(45)
        + ".",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="left",
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel (b) top: Bottom-up ladder across synthetic soil consortia
    # ------------------------------------------------------------------
    ax_b1 = fig.add_axes((0.512, 0.580, 0.474, 0.312))
    ax_b1.axis("off")
    ax_b1.set_xlim(0.0, 10.0)
    ax_b1.set_ylim(0.0, 4.5)

    ax_b1.text(
        0.08,
        4.34,
        f"Synthetic soil consortia (up to 8 bacterial species) {_cite(47)}",
        fontsize=6.25,
        fontweight="bold",
        color=INK,
        va="top",
        ha="left",
    )

    ladder_y = 2.54
    _draw_rounded_box(
        ax_b1, 1.54, ladder_y, 2.86, 2.02, BLUE_BG, BLUE, lw=0.90, zorder=3
    )
    ax_b1.text(
        1.54,
        ladder_y,
        "Pairwise (2 spp.)\nUnique stable\noutcomes",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_b1, 5.00, ladder_y, 2.86, 2.02, GREEN_BG, GREEN, lw=0.90, zorder=3
    )
    ax_b1.text(
        5.00,
        ladder_y,
        "3-species sets\nPairwise predicts\nsurvival (~90%)",
        fontsize=6.0,
        fontweight="bold",
        color=GREEN_TXT,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_b1, 8.46, ladder_y, 2.86, 2.02, PURPLE_BG, PURPLE, lw=0.90, zorder=3
    )
    ax_b1.text(
        8.46,
        ladder_y,
        "7- to 8-species\nNeeds 3-species\noutcomes",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    for x0, x1, col in ((3.03, 3.51, BLUE), (6.49, 6.97, PURPLE)):
        ax_b1.annotate(
            "",
            xy=(x1, ladder_y),
            xytext=(x0, ladder_y),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.32,head_width=0.16",
                color=col,
                lw=1.15,
            ),
            zorder=4,
        )

    ax_b1.text(
        5.0,
        0.60,
        "Nearly all competitions yield unique stable communities\nindependent of initial fractions",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="center",
    )

    # ------------------------------------------------------------------
    # Panel (b) middle: Data-anchored pairwise prediction accuracy (~90%)
    # ------------------------------------------------------------------
    ax_b2 = fig.add_axes((0.522, 0.415, 0.454, 0.130))
    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)

    ax_b2.barh(
        (0.45,),
        (90.0,),
        height=0.46,
        color=GREEN,
        edgecolor=INK,
        linewidth=0.55,
        zorder=3,
    )
    ax_b2.text(
        1.5,
        0.84,
        f"Pairwise prediction of 3-species survival {_cite(47)}",
        fontsize=6.15,
        fontweight="bold",
        color=GREEN_TXT,
        va="bottom",
        ha="left",
        zorder=5,
    )
    ax_b2.text(
        92.2,
        0.45,
        "~90%",
        fontsize=6.8,
        fontweight="bold",
        color=GREEN_TXT,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b2.set_xlim(0.0, 114.0)
    ax_b2.set_ylim(0.05, 1.34)
    ax_b2.set_xticks((0, 25, 50, 75, 100))
    ax_b2.set_yticks(())
    ax_b2.set_xlabel("Prediction accuracy (%)", fontsize=6.9, labelpad=2.0)

    # ------------------------------------------------------------------
    # Panel (b) bottom: Synthetic gut consortium & scope caveat card
    # ------------------------------------------------------------------
    ax_b3 = fig.add_axes((0.512, 0.040, 0.474, 0.254))
    ax_b3.axis("off")
    ax_b3.set_xlim(0.0, 10.0)
    ax_b3.set_ylim(0.0, 4.4)

    _draw_rounded_box(
        ax_b3,
        5.00,
        2.20,
        9.72,
        4.10,
        GREY_BG,
        GREY_BAND,
        lw=0.75,
        pad=0.05,
        zorder=2,
    )
    ax_b3.text(
        0.38,
        3.74,
        "Synthetic gut consortium & scope limits",
        fontsize=6.15,
        fontweight="bold",
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b3.text(
        0.38,
        2.54,
        "\u2022 Synthetic human gut: pairwise outweigh higher-order;\n"
        + "   mixed +/\u2212 interactions enable coexistence via\n"
        + "   negative feedback "
        + _cite(44)
        + ".",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b3.text(
        0.38,
        0.86,
        "\u2022 Simplified microcosms do not show that simple\n"
        + "   assembly rules govern natural communities "
        + _cite(40, 45, 47)
        + ".",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="left",
        zorder=5,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 55.3 (microbial community assembly)."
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
        args.out_dir, "fig55_3_community_assembly_family_convergence"
    )
    fig = build_figure()
    check_and_save(fig, out_stem)


if __name__ == "__main__":
    main()