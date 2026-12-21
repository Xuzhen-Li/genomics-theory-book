# FILE: fig55_4_vineyard_botrytis_fungicide_resistance.py
"""Figure 55.4: Fungicide resistance in vineyard grey mould and wheat G143A spread.

Illustrative schematic and field-value summary drawn from Chapter 55 theory and
cited literature (refs 92, 93, 94, 96; not raw empirical measurements).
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


def build_figure():
    _configure_style()
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor="white")

    # Aligned panel letters and concise panel titles (safe under both fonts)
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
        0.264,
        0.916,
        "Fungicide resistance in "
        + r"$\mathbfit{Botrytis}$ "
        + _cite(92, 93, 96),
        fontsize=7.1,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )
    fig.text(
        0.758,
        0.916,
        "Wheat "
        + r"$\mathbfit{M.\,graminicola}$"
        + " G143A selection "
        + _cite(94),
        fontsize=7.1,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )

    # ------------------------------------------------------------------
    # Panel (a): Botrytis fungicide resistance & French vineyard species
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.022, 0.045, 0.472, 0.840))
    ax_a.axis("off")
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 9.6)

    # Top block: Repeated fungicide resistance evolution in Botrytis cinerea
    _draw_rounded_box(
        ax_a, 5.00, 7.50, 9.72, 3.72, RED_BG, RED, lw=0.90, zorder=2
    )
    ax_a.text(
        5.00,
        9.00,
        "Repeated fungicide resistance in "
        + r"$\mathbfit{Botrytis\,cinerea}$ "
        + _cite(92, 93),
        fontsize=6.05,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Two mechanism boxes inside top block
    _draw_rounded_box(
        ax_a, 2.55, 7.90, 4.10, 0.92, "white", RED, lw=0.75, zorder=3
    )
    ax_a.text(
        2.55,
        7.90,
        "Target-site mutations",
        fontsize=6.1,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_a, 7.45, 7.90, 4.10, 0.92, "white", RED, lw=0.75, zorder=3
    )
    ax_a.text(
        7.45,
        7.90,
        "Drug efflux transport",
        fontsize=6.1,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Converging arrows down to multiresistant outcome strip
    ax_a.annotate(
        "",
        xy=(4.10, 6.86),
        xytext=(2.85, 7.36),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.35,head_width=0.18",
            color=RED_DARK,
            lw=1.1,
        ),
        zorder=4,
    )
    ax_a.annotate(
        "",
        xy=(5.90, 6.86),
        xytext=(7.15, 7.36),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.35,head_width=0.18",
            color=RED_DARK,
            lw=1.1,
        ),
        zorder=4,
    )

    ax_a.text(
        5.00,
        6.22,
        "Excessive spraying selects multiresistant strains (strawberry "
        + _cite(93)
        + ");\n"
        + "broad azole use hastens cross-environment resistance "
        + _cite(92)
        + ".",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Middle block: French vineyard sympatric coexistence without gene flow
    _draw_rounded_box(
        ax_a, 5.00, 3.68, 9.72, 3.16, GREEN_BG, GREEN, lw=0.90, zorder=2
    )
    ax_a.text(
        5.00,
        4.92,
        f"French vineyards: sympatric species on grapevine {_cite(96)}",
        fontsize=6.15,
        fontweight="bold",
        color=GREEN_TXT,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_a, 2.38, 3.30, 4.04, 1.94, BLUE_BG, BLUE, lw=0.85, zorder=3
    )
    ax_a.text(
        2.38,
        3.82,
        r"$\mathbfit{Botrytis\,cinerea}$",
        fontsize=6.25,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_a.text(
        2.38,
        2.92,
        "Predominant on grapevine\n(grey mould pathogen)",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    _draw_rounded_box(
        ax_a, 7.62, 3.30, 4.04, 1.94, "white", GREY_TXT, lw=0.80, zorder=3
    )
    ax_a.text(
        7.62,
        3.82,
        r"$\mathbfit{B.\,pseudocinerea}$",
        fontsize=6.25,
        fontweight="bold",
        color=GREY_DARK,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_a.text(
        7.62,
        2.92,
        "Cryptic species; probably\nnegligible role in epidemics",
        fontsize=6.0,
        color=GREY_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Dashed reproductive-isolation divider between the two species cards
    ax_a.plot(
        (5.00, 5.00),
        (2.32, 4.32),
        color=RED_DARK,
        lw=0.95,
        ls="--",
        zorder=4,
    )
    ax_a.text(
        5.00,
        3.30,
        "No\ngene\nflow",
        fontsize=6.0,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        bbox=dict(
            boxstyle="round,pad=0.14",
            facecolor=GREEN_BG,
            edgecolor="none",
        ),
        zorder=6,
    )

    # Bottom evidence-gap strip (matching chapter's vineyard survey gap)
    _draw_rounded_box(
        ax_a,
        5.00,
        0.96,
        9.72,
        1.60,
        ORANGE_BG,
        ORANGE,
        lw=0.85,
        ls="--",
        pad=0.05,
        zorder=2,
    )
    ax_a.text(
        5.00,
        1.36,
        "Vineyard evidence gap: resistance-allele surveys needed",
        fontsize=6.05,
        fontweight="bold",
        color=ORANGE_TXT,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_a.text(
        5.00,
        0.58,
        "Field studies needed for grapevine "
        + r"$\mathit{B.\,cinerea}$"
        + " & mildews.",
        fontsize=6.0,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel (b) top: Wheat M. graminicola cyt b G143A field selection
    # ------------------------------------------------------------------
    ax_b1 = fig.add_axes((0.585, 0.375, 0.392, 0.505))
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)

    # Short dotted 90% threshold guide strictly around the After 2 sprays bar
    ax_b1.plot(
        (1.52, 2.48),
        (90.0, 90.0),
        color=RED_DARK,
        linewidth=0.75,
        linestyle=":",
        alpha=0.85,
        zorder=2,
    )

    bar_w = 0.52
    # Stage 0: 35% before spray (airborne ascospores)
    ax_b1.bar(
        (0.0,),
        (35.0,),
        width=bar_w,
        color=BLUE,
        edgecolor=INK,
        linewidth=0.55,
        zorder=3,
    )
    # Stage 1: 80% after 1 spray (airborne ascospores)
    ax_b1.bar(
        (1.0,),
        (80.0,),
        width=bar_w,
        color=ORANGE,
        edgecolor=INK,
        linewidth=0.55,
        zorder=3,
    )
    # Stage 2: >90% after 2 sprays (solid to 90% + dashed red upper cap)
    ax_b1.bar(
        (2.0,),
        (90.0,),
        width=bar_w,
        color=RED,
        edgecolor=INK,
        linewidth=0.55,
        zorder=3,
    )
    ax_b1.bar(
        (2.0,),
        (6.0,),
        bottom=(90.0,),
        width=bar_w,
        color=RED_BG,
        edgecolor=RED,
        linewidth=0.65,
        linestyle="--",
        zorder=3,
    )

    ax_b1.text(
        0.0,
        38.5,
        "35%",
        fontsize=6.9,
        fontweight="bold",
        color=BLUE_DARK,
        va="bottom",
        ha="center",
        zorder=5,
    )
    ax_b1.text(
        1.0,
        83.5,
        "80%",
        fontsize=6.9,
        fontweight="bold",
        color=ORANGE_TXT,
        va="bottom",
        ha="center",
        zorder=5,
    )
    ax_b1.text(
        2.0,
        99.0,
        ">90%",
        fontsize=6.9,
        fontweight="bold",
        color=RED_DARK,
        va="bottom",
        ha="center",
        zorder=5,
    )

    # Narrow context note in upper-left open whitespace above the 35% bar
    ax_b1.text(
        -0.46,
        113.0,
        "Quinone outside inhibitor\nsprays (wheat, cyt b)",
        fontsize=6.0,
        fontweight="bold",
        color=INK,
        va="top",
        ha="left",
        zorder=5,
    )
    ax_b1.text(
        -0.46,
        92.0,
        "Before & 1 spray:\nairborne ascospores\n2 sprays: most leaves\n& aerosols (>90%)",
        fontsize=6.0,
        color=GREY_DARK,
        va="top",
        ha="left",
        zorder=5,
    )

    ax_b1.set_xlim(-0.52, 2.52)
    ax_b1.set_ylim(0.0, 117.0)
    ax_b1.set_xticks((0.0, 1.0, 2.0))
    ax_b1.set_xticklabels(("Before\nspray", "After\n1 spray", "After\n2 sprays"))
    ax_b1.set_yticks((0, 25, 50, 75, 100))
    ax_b1.set_ylabel("G143A frequency (%)", fontsize=7.5, labelpad=3.0)

    # ------------------------------------------------------------------
    # Panel (b) bottom: Airborne spatial spread scale (up to 85 m, ref 94)
    # ------------------------------------------------------------------
    ax_b2 = fig.add_axes((0.585, 0.045, 0.392, 0.210))
    ax_b2.axis("off")
    ax_b2.set_xlim(0.0, 100.0)
    ax_b2.set_ylim(0.0, 4.2)

    ax_b2.text(
        0.0,
        3.95,
        f"Airborne spread of resistant spores {_cite(94)}",
        fontsize=6.35,
        fontweight="bold",
        color=INK,
        va="top",
        ha="left",
    )

    # Treated wheat plot box at 0 m
    ax_b2.add_patch(
        mpatches.Rectangle(
            (0.0, 1.55),
            17.5,
            1.25,
            facecolor=RED_BG,
            edgecolor=RED,
            linewidth=0.85,
            zorder=3,
        )
    )
    ax_b2.text(
        8.75,
        2.175,
        "Treated\nplot",
        fontsize=6.0,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Distance dispersal arrow up to 85 m
    ax_b2.annotate(
        "",
        xy=(95.5, 2.175),
        xytext=(19.0, 2.175),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.45,head_width=0.22",
            color=RED,
            lw=1.45,
        ),
        zorder=4,
    )
    ax_b2.text(
        57.0,
        2.62,
        "Spread up to 85 m",
        fontsize=6.35,
        fontweight="bold",
        color=RED_DARK,
        va="bottom",
        ha="center",
        zorder=5,
    )

    # Clean scale baseline marks at 0 m and 85 m
    ax_b2.plot((17.5, 17.5), (1.15, 1.52), color=GREY_DARK, lw=0.75, zorder=3)
    ax_b2.plot((95.5, 95.5), (1.15, 1.52), color=RED_DARK, lw=0.75, zorder=3)
    ax_b2.text(
        17.5,
        0.92,
        "0 m",
        fontsize=6.1,
        color=GREY_DARK,
        va="top",
        ha="center",
    )
    ax_b2.text(
        95.5,
        0.92,
        "85 m",
        fontsize=6.1,
        fontweight="bold",
        color=RED_DARK,
        va="top",
        ha="center",
    )
    ax_b2.text(
        56.5,
        0.92,
        "Airborne aerosols from treated plot",
        fontsize=6.0,
        color=GREY_DARK,
        va="top",
        ha="center",
    )

    return fig


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 55.4 (vineyard Botrytis and wheat G143A)."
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
        args.out_dir, "fig55_4_vineyard_botrytis_fungicide_resistance"
    )
    fig = build_figure()
    check_and_save(fig, out_stem)


if __name__ == "__main__":
    main()