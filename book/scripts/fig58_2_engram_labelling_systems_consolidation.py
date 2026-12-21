# fig58_2_engram_labelling_systems_consolidation.py
"""Figure 58.2: Engram cell labelling, manipulation and systems consolidation in mice.

Illustrative schematic drawn for this book from chapter concepts and cited
literature (refs 2, 59, 63; not raw empirical data).
"""

import argparse
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.colors import to_rgb

MM = 1.0 / 25.4
BLUE = "#1F72AE"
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


def _cite(*nums):
    return "[" + ", ".join(str(x) for x in nums) + "]"


def _rel_luminance(rgb):
    r, g, b = rgb
    vals = []
    for c in (r, g, b):
        if c <= 0.03928:
            vals.append(c / 12.92)
        else:
            vals.append(((c + 0.055) / 1.055) ** 2.4)
    rl, gl, bl = vals
    return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl


def _contrast_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()
    errors = []

    for txt in fig.findobj(matplotlib.text.Text):
        if not txt.get_visible() or not txt.get_text().strip():
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0: {txt.get_text()!r}")
        fg = to_rgb(txt.get_color())
        bg = (1.0, 1.0, 1.0)
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            bg = to_rgb(bbox_patch.get_facecolor())
        ratio = _contrast_ratio(fg, bg)
        if ratio < 4.5 - 1e-6:
            errors.append(f"Low contrast {ratio:.2f}: {txt.get_text()!r}")
        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            errors.append(
                f"Text out of figure bounds ({bb.x0:.1f},{bb.y0:.1f},"
                f"{bb.x1:.1f},{bb.y1:.1f}) vs ({fig_w},{fig_h}): {txt.get_text()!r}"
            )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.8, radius=0.025):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, p1, p2, color, lw=1.2, ls="-"):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        color=color, linewidth=lw, linestyle=ls, zorder=4
    )
    ax.add_patch(arr)
    return arr


def build_figure():
    plt.rcParams.update({
        "font.family": ["Liberation Sans", "DejaVu Sans"],
        "svg.fonttype": "none",
        "savefig.dpi": 300,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "font.size": 7.0,
    })

    fig = plt.figure(figsize=(160 * MM, 84 * MM), facecolor="white")

    # Panel labels
    fig.text(0.015, 0.92, "a", fontsize=10, fontweight="bold", va="bottom", color="black")
    fig.text(0.510, 0.92, "b", fontsize=10, fontweight="bold", va="bottom", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Activity-dependent tagging & optogenetic reactivation
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.02, 0.05, 0.46, 0.85))
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.axis("off")

    ax_a.text(
        0.50, 0.97, "Engram tagging and optogenetic recall",
        ha="center", va="top", fontsize=7.8, fontweight="bold", color="black"
    )

    _draw_box(ax_a, 0.06, 0.67, 0.88, 0.21, ORANGE_BG, ORANGE, lw=0.9)
    ax_a.text(
        0.50, 0.835, "1. Fear conditioning (Context A)",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=ORANGE_TXT, zorder=3
    )
    ax_a.text(
        0.50, 0.74, "Sparse active dentate gyrus (DG) neurons\nlabelled with channelrhodopsin-2 (ChR2)",
        ha="center", va="center", fontsize=6.3, color="#222222", zorder=3
    )

    _draw_arrow(ax_a, (0.50, 0.67), (0.50, 0.59), "#444444", lw=1.1)

    _draw_box(ax_a, 0.06, 0.39, 0.88, 0.19, GREY_LIGHT, GREY_BAND, lw=0.8)
    ax_a.text(
        0.50, 0.535, "2. Neutral Context B (light OFF)",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color="#333333", zorder=3
    )
    ax_a.text(
        0.50, 0.45, "Tagged DG engram inactive \u2192 baseline exploration\n(no fear expression)",
        ha="center", va="center", fontsize=6.3, color="#222222", zorder=3
    )

    _draw_arrow(ax_a, (0.50, 0.39), (0.50, 0.31), BLUE, lw=1.2)

    _draw_box(ax_a, 0.06, 0.10, 0.88, 0.20, BLUE_BG, BLUE, lw=0.9)
    ax_a.text(
        0.50, 0.255, "3. Neutral Context B (blue light ON)",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=BLUE, zorder=3
    )
    ax_a.text(
        0.50, 0.165, "Optogenetic reactivation of tagged DG cells\ninduces freezing (sufficient for recall)",
        ha="center", va="center", fontsize=6.3, color="#222222", zorder=3
    )

    ax_a.text(
        0.96, 0.01, f"Mouse DG engram schematic {_cite(2, 63)}",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    # ------------------------------------------------------------------
    # Panel (b): Systems consolidation over time (Recent -> Remote)
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.52, 0.05, 0.46, 0.85))
    ax_b.set_xlim(0.0, 1.0)
    ax_b.set_ylim(0.0, 1.0)
    ax_b.axis("off")

    ax_b.text(
        0.50, 0.97, "Systems consolidation over time",
        ha="center", va="top", fontsize=7.8, fontweight="bold", color="black"
    )

    ax_b.text(0.24, 0.88, "Initial learning\n(recent)", ha="center", va="center", fontsize=6.7, fontweight="bold", color="#222222")
    ax_b.text(0.76, 0.88, "Remote memory\n(consolidated)", ha="center", va="center", fontsize=6.7, fontweight="bold", color="#222222")

    # Row 1: Prefrontal neocortex (PFC)
    _draw_box(ax_b, 0.04, 0.62, 0.40, 0.17, GREY_LIGHT, GREY_BAND, lw=0.8)
    ax_b.text(0.24, 0.745, "Prefrontal cortex (PFC)", ha="center", va="center", fontsize=6.4, fontweight="bold", color="#333333", zorder=3)
    ax_b.text(0.24, 0.665, "Silent / immature\nengram generated", ha="center", va="center", fontsize=6.1, color="#444444", zorder=3)

    _draw_box(ax_b, 0.56, 0.62, 0.40, 0.17, GREEN_BG, GREEN, lw=0.9)
    ax_b.text(0.76, 0.745, "Prefrontal cortex (PFC)", ha="center", va="center", fontsize=6.4, fontweight="bold", color=GREEN_TXT, zorder=3)
    ax_b.text(0.76, 0.665, "Mature active engram\n(remote recall)", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    _draw_arrow(ax_b, (0.44, 0.705), (0.56, 0.705), GREEN, lw=1.2)

    # Row 2: Hippocampus (HPC)
    _draw_box(ax_b, 0.04, 0.37, 0.40, 0.17, BLUE_BG, BLUE, lw=0.9)
    ax_b.text(0.24, 0.495, "Hippocampus (HPC)", ha="center", va="center", fontsize=6.4, fontweight="bold", color=BLUE, zorder=3)
    ax_b.text(0.24, 0.415, "Active engram\n(supports PFC maturation)", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    _draw_box(ax_b, 0.56, 0.37, 0.40, 0.17, GREY_LIGHT, GREY_BAND, lw=0.8)
    ax_b.text(0.76, 0.495, "Hippocampus (HPC)", ha="center", va="center", fontsize=6.4, fontweight="bold", color="#555555", zorder=3)
    ax_b.text(0.76, 0.415, "Silent engram\n(no longer required)", ha="center", va="center", fontsize=6.1, color="#444444", zorder=3)

    _draw_arrow(ax_b, (0.44, 0.455), (0.56, 0.455), GREY_TXT, lw=1.1, ls="--")
    _draw_arrow(ax_b, (0.38, 0.54), (0.62, 0.62), BLUE, lw=1.0, ls=":")

    # Row 3: Basolateral amygdala (BLA)
    _draw_box(ax_b, 0.04, 0.12, 0.40, 0.17, RED_BG, RED, lw=0.9)
    ax_b.text(0.24, 0.245, "Basolateral amygdala", ha="center", va="center", fontsize=6.4, fontweight="bold", color=RED_TXT, zorder=3)
    ax_b.text(0.24, 0.165, "Active fear engram", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    _draw_box(ax_b, 0.56, 0.12, 0.40, 0.17, RED_BG, RED, lw=0.9)
    ax_b.text(0.76, 0.245, "Basolateral amygdala", ha="center", va="center", fontsize=6.4, fontweight="bold", color=RED_TXT, zorder=3)
    ax_b.text(0.76, 0.165, "Active engram\nmaintained", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    _draw_arrow(ax_b, (0.44, 0.205), (0.56, 0.205), RED, lw=1.2)

    ax_b.text(
        0.96, 0.01, f"Systems consolidation schematic {_cite(2, 59)}",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 58.2.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.out_dir, "fig58_2_engram_labelling_systems_consolidation")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()