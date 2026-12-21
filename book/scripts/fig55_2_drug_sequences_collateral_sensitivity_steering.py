# FILE: fig55_2_drug_sequences_collateral_sensitivity_steering.py
"""Figure 55.2: Sequential drug orders, collateral sensitivity and steering limits.

Illustrative summary and schematic drawn from Chapter 55 theory and cited
literature (refs 28, 29, 30, 31, 37; not raw empirical measurements).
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
        0.268,
        0.915,
        "2-to-4-drug orders (15 "
        + r"$\mathbfit{E.\,coli}$"
        + " \u03b2-lactam landscapes) "
        + _cite(31),
        fontsize=7.6,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )
    fig.text(
        0.758,
        0.915,
        f"Collateral sensitivity vs cross-resistance {_cite(28, 29, 30, 37)}",
        fontsize=7.6,
        fontweight="bold",
        va="bottom",
        ha="center",
        color=INK,
    )

    # ------------------------------------------------------------------
    # Panel (a) top: Quantitative summary of 2-to-4-drug sequences (ref 31)
    # ------------------------------------------------------------------
    ax_a1 = fig.add_axes((0.055, 0.535, 0.425, 0.345))
    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)

    ax_a1.barh(
        (1.42,),
        (70.0,),
        height=0.40,
        color=RED,
        edgecolor=INK,
        linewidth=0.5,
        zorder=3,
    )
    ax_a1.barh(
        (0.28,),
        (30.0,),
        height=0.40,
        color=BLUE,
        edgecolor=INK,
        linewidth=0.5,
        zorder=3,
    )

    ax_a1.text(
        1.5,
        1.74,
        "Promoted resistance to final drug",
        fontsize=6.6,
        fontweight="bold",
        color=RED_DARK,
        va="bottom",
        ha="left",
        zorder=5,
    )
    ax_a1.text(
        72.8,
        1.42,
        "~70%",
        fontsize=7.2,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="left",
        zorder=5,
    )

    ax_a1.text(
        1.5,
        0.60,
        "Remaining orders (incl. optimal steering)",
        fontsize=6.6,
        fontweight="bold",
        color=BLUE_DARK,
        va="bottom",
        ha="left",
        zorder=5,
    )
    ax_a1.text(
        32.8,
        0.28,
        "~30%",
        fontsize=7.2,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="left",
        zorder=5,
    )

    ax_a1.set_xlim(0.0, 104.0)
    ax_a1.set_ylim(-0.18, 2.28)
    ax_a1.set_xticks((0, 25, 50, 75, 100))
    ax_a1.set_yticks(())
    ax_a1.set_xlabel(
        "Share of 2-to-4-drug sequences (%)", fontsize=7.3, labelpad=3.0
    )

    # ------------------------------------------------------------------
    # Panel (a) bottom: Non-commutativity & irreversibility schematic
    # ------------------------------------------------------------------
    ax_a2 = fig.add_axes((0.048, 0.045, 0.438, 0.370))
    ax_a2.axis("off")
    ax_a2.set_xlim(0.0, 10.0)
    ax_a2.set_ylim(0.0, 6.2)

    ax_a2.text(
        0.05,
        5.95,
        f"Markov landscape model: non-commutative drug order {_cite(31)}",
        fontsize=6.7,
        fontweight="bold",
        color=INK,
        va="top",
        ha="left",
    )

    # Row 1: Drug A -> Drug B -> Final drug => Promotes resistance
    y_r1 = 4.25
    row1_boxes = (
        (0.84, 1.38, "Drug A"),
        (2.84, 1.38, "Drug B"),
        (4.92, 1.56, "Final drug"),
    )
    for cx, bw, lbl in row1_boxes:
        _draw_rounded_box(
            ax_a2, cx, y_r1, bw, 1.05, "white", GREY_TXT, lw=0.75, zorder=3
        )
        ax_a2.text(
            cx,
            y_r1,
            lbl,
            fontsize=6.3,
            color=INK,
            va="center",
            ha="center",
            zorder=5,
        )
    for x0, x1 in ((1.60, 2.08), (3.60, 4.08), (5.77, 6.42)):
        ax_a2.annotate(
            "",
            xy=(x1, y_r1),
            xytext=(x0, y_r1),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.35,head_width=0.18",
                color=RED,
                lw=1.15,
            ),
            zorder=4,
        )
    _draw_rounded_box(
        ax_a2, 8.20, y_r1, 3.30, 1.24, RED_BG, RED, lw=0.85, zorder=3
    )
    ax_a2.text(
        8.20,
        y_r1,
        "Promotes\nresistance (~70%)",
        fontsize=6.2,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Row 2: Drug B -> Drug A -> Final drug => Probabilistic steering
    y_r2 = 2.15
    row2_boxes = (
        (0.84, 1.38, "Drug B"),
        (2.84, 1.38, "Drug A"),
        (4.92, 1.56, "Final drug"),
    )
    for cx, bw, lbl in row2_boxes:
        _draw_rounded_box(
            ax_a2, cx, y_r2, bw, 1.05, "white", BLUE, lw=0.80, zorder=3
        )
        ax_a2.text(
            cx,
            y_r2,
            lbl,
            fontsize=6.3,
            color=INK,
            va="center",
            ha="center",
            zorder=5,
        )
    for x0, x1 in ((1.60, 2.08), (3.60, 4.08), (5.77, 6.42)):
        ax_a2.annotate(
            "",
            xy=(x1, y_r2),
            xytext=(x0, y_r2),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.35,head_width=0.18",
                color=BLUE,
                lw=1.15,
            ),
            zorder=4,
        )
    _draw_rounded_box(
        ax_a2, 8.20, y_r2, 3.30, 1.24, BLUE_BG, BLUE, lw=0.85, zorder=3
    )
    ax_a2.text(
        8.20,
        y_r2,
        "Optimal steering\n(avoids resistance)",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    ax_a2.text(
        5.0,
        0.48,
        "Non-commutative (A \u2192 B \u2260 B \u2192 A) and generally irreversible selection",
        fontsize=6.15,
        color=GREY_DARK,
        va="center",
        ha="center",
    )

    # ------------------------------------------------------------------
    # Panel (b): Collateral sensitivity vs stochastic cross-resistance
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.045, 0.470, 0.840))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 9.6)

    # Stage 1: Susceptible ancestor
    _draw_rounded_box(
        ax_b, 0.96, 6.68, 1.66, 1.28, "white", INK, lw=0.85, zorder=3
    )
    ax_b.text(
        0.96,
        6.68,
        "Susceptible\nancestor",
        fontsize=6.25,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Arrow: Drug 1 selection (wide gap so "Drug 1" sits comfortably centered)
    ax_b.annotate(
        "",
        xy=(2.90, 6.68),
        xytext=(1.88, 6.68),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.38,head_width=0.20",
            color=GREY_DARK,
            lw=1.2,
        ),
        zorder=4,
    )
    ax_b.text(
        2.39,
        7.05,
        "Drug 1",
        fontsize=6.15,
        fontweight="bold",
        color=GREY_DARK,
        va="bottom",
        ha="center",
        zorder=5,
    )

    # Stage 2: Drug 1-resistant replicates
    _draw_rounded_box(
        ax_b, 3.84, 6.68, 1.70, 1.54, GREY_BG, GREY_DARK, lw=0.85, zorder=3
    )
    ax_b.text(
        3.84,
        6.68,
        "Drug 1-\nresistant\nreplicates",
        fontsize=6.2,
        fontweight="bold",
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Bifurcation arrows into upper (collateral sensitivity) & lower (cross-resistance)
    ax_b.annotate(
        "",
        xy=(5.40, 8.24),
        xytext=(4.76, 7.12),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=GREEN,
            lw=1.35,
            connectionstyle="arc3,rad=-0.15",
        ),
        zorder=4,
    )
    ax_b.annotate(
        "",
        xy=(5.40, 5.12),
        xytext=(4.76, 6.24),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.40,head_width=0.22",
            color=RED,
            lw=1.35,
            connectionstyle="arc3,rad=0.15",
        ),
        zorder=4,
    )

    # Upper card: Collateral sensitivity (GREEN, generous inner padding)
    _draw_rounded_box(
        ax_b, 7.66, 8.24, 4.30, 1.84, GREEN_BG, GREEN, lw=0.95, zorder=3
    )
    ax_b.text(
        7.66,
        8.70,
        f"Collateral sensitivity {_cite(28, 29)}",
        fontsize=6.35,
        fontweight="bold",
        color=GREEN_TXT,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_b.text(
        7.66,
        7.82,
        "Induces Drug 2 susceptibility;\nsequential steering works",
        fontsize=6.05,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Lower card: Cross-resistance (RED, generous inner padding)
    _draw_rounded_box(
        ax_b, 7.66, 5.12, 4.30, 1.84, RED_BG, RED, lw=0.95, zorder=3
    )
    ax_b.text(
        7.66,
        5.58,
        f"Cross-resistance {_cite(28, 29)}",
        fontsize=6.35,
        fontweight="bold",
        color=RED_DARK,
        va="center",
        ha="center",
        zorder=5,
    )
    ax_b.text(
        7.66,
        4.70,
        "Stochastic genetic divergence;\nDrug 2 steering fails",
        fontsize=6.05,
        color=INK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Concise note under left stages explaining stochastic replicate outcomes
    ax_b.text(
        2.39,
        4.78,
        "Same Drug 1 exposure\ncan yield opposite\nDrug 2 outcomes",
        fontsize=6.05,
        color=GREY_DARK,
        va="center",
        ha="center",
        zorder=5,
    )

    # Bottom constraint summary card (ORANGE tint)
    _draw_rounded_box(
        ax_b,
        4.98,
        1.78,
        9.66,
        3.08,
        ORANGE_BG,
        ORANGE,
        lw=0.85,
        pad=0.05,
        zorder=2,
    )
    ax_b.text(
        0.42,
        2.92,
        "Empirical and clinical limits on steering",
        fontsize=6.6,
        fontweight="bold",
        color=ORANGE_TXT,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b.text(
        0.42,
        2.06,
        "\u2022 Divergence: "
        + r"$\it{E.\,coli}$ "
        + _cite(28)
        + "; 160 "
        + r"$\it{P.\,aeruginosa}$"
        + " lines\n"
        + "   via alternative paths ("
        + r"$\it{nalC}$, $\it{mexZ}$, $\it{pmrB}$"
        + ") "
        + _cite(29),
        fontsize=6.1,
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )
    ax_b.text(
        0.42,
        0.92,
        f"\u2022 Multidrug negative interactions {_cite(30)}; hospital\n"
        f"   cycling unlikely to beat mixing {_cite(37)}",
        fontsize=6.1,
        color=INK,
        va="center",
        ha="left",
        zorder=5,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 55.2 (sequential drug orders and steering)."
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
        args.out_dir, "fig55_2_drug_sequences_collateral_sensitivity_steering"
    )
    fig = build_figure()
    check_and_save(fig, out_stem)


if __name__ == "__main__":
    main()