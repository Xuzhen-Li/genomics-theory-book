# fig58_1_predictive_processing_visuomotor_mismatch.py
"""Figure 58.1: Predictive processing and visuomotor mismatch in sensory cortex.

Illustrative schematic drawn for this book from chapter concepts and cited
literature (refs 6, 7, 74, 75; not raw empirical data).
"""

import argparse
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.colors import to_rgb
import numpy as np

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


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.8, radius=0.02):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, p1, p2, color, lw=1.2, rad=0.0, ls="-"):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        connectionstyle=f"arc3,rad={rad}",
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
    fig.text(0.515, 0.92, "b", fontsize=10, fontweight="bold", va="bottom", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Hierarchical predictive coding schematic
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.035, 0.05, 0.46, 0.85))
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.axis("off")

    ax_a.text(
        0.50, 0.97, "Hierarchical predictive coding",
        ha="center", va="top", fontsize=8.0, fontweight="bold", color="black"
    )

    levels = (
        ("Higher cortical area", 0.72),
        ("Intermediate area", 0.46),
        ("Lower sensory cortex", 0.20),
    )

    for label, y0 in levels:
        _draw_box(ax_a, 0.14, y0, 0.705, 0.18, GREY_LIGHT, GREY_BAND, lw=0.7, radius=0.025)
        ax_a.text(
            0.50, y0 + 0.145, label,
            ha="center", va="center", fontsize=6.6, fontweight="bold", color="#222222", zorder=3
        )
        _draw_box(ax_a, 0.17, y0 + 0.02, 0.28, 0.09, BLUE_BG, BLUE, lw=0.8, radius=0.018)
        ax_a.text(
            0.31, y0 + 0.065, "Prediction\nunits",
            ha="center", va="center", fontsize=6.2, color=BLUE, fontweight="bold", zorder=3
        )
        _draw_box(ax_a, 0.55, y0 + 0.02, 0.28, 0.09, RED_BG, RED, lw=0.8, radius=0.018)
        ax_a.text(
            0.69, y0 + 0.065, "Error\nunits",
            ha="center", va="center", fontsize=6.2, color=RED_TXT, fontweight="bold", zorder=3
        )
        _draw_arrow(ax_a, (0.455, y0 + 0.065), (0.545, y0 + 0.065), "#333333", lw=0.9)
        ax_a.text(
            0.50, y0 + 0.088, "\u2212",
            ha="center", va="center", fontsize=7.5, fontweight="bold", color="#333333"
        )

    _draw_box(ax_a, 0.30, 0.03, 0.40, 0.09, GREEN_BG, GREEN, lw=0.8, radius=0.02)
    ax_a.text(
        0.50, 0.075, "Sensory input",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=GREEN_TXT, zorder=3
    )

    _draw_arrow(ax_a, (0.24, 0.72), (0.24, 0.64), BLUE, lw=1.3)
    _draw_arrow(ax_a, (0.24, 0.46), (0.24, 0.38), BLUE, lw=1.3)

    _draw_arrow(ax_a, (0.76, 0.38), (0.76, 0.46), RED, lw=1.3)
    _draw_arrow(ax_a, (0.76, 0.64), (0.76, 0.72), RED, lw=1.3)
    _draw_arrow(ax_a, (0.62, 0.12), (0.69, 0.20), GREEN, lw=1.2)

    ax_a.text(
        0.06, 0.55, "Top-down\npredictions\n(feedback)",
        ha="center", va="center", fontsize=6.3, color=BLUE, fontweight="bold"
    )
    ax_a.text(
        0.965, 0.55, "Residual\nerrors\n(feedforward)",
        ha="center", va="center", fontsize=6.3, color=RED_TXT, fontweight="bold"
    )

    ax_a.text(
        0.98, 0.01, f"Schematic {_cite(6, 7)}",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    # ------------------------------------------------------------------
    # Panel (b): Mouse V1 L2/3 visuomotor mismatch (illustrative)
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.585, 0.18, 0.385, 0.66))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    t = np.linspace(0.0, 6.0, 400)
    vm_depol = np.zeros_like(t)
    vm_hyper = np.zeros_like(t)

    mismatch_mask = (t >= 2.5) & (t <= 3.7)
    tau = (t[mismatch_mask] - 2.5) / 1.2
    pulse = np.sin(np.pi * tau) ** 1.4
    vm_depol[mismatch_mask] = 4.2 * pulse
    vm_hyper[mismatch_mask] = -3.0 * pulse

    ax_b.axvspan(2.5, 3.7, color=ORANGE_BG, zorder=0)
    ax_b.axhline(0.0, color=GREY_BAND, linestyle="--", linewidth=0.7, zorder=1)

    ax_b.plot(t, vm_depol, color=RED, linewidth=1.4, label="Depolarising L2/3 neuron", zorder=3)
    ax_b.plot(t, vm_hyper, color=BLUE, linewidth=1.4, label="Hyperpolarising L2/3 neuron", zorder=3)

    ax_b.set_xlim(0.0, 6.0)
    ax_b.set_ylim(-4.6, 6.2)
    ax_b.set_xticks((1.0, 3.1, 5.0))
    ax_b.set_xticklabels(("Coupled\nflow", "Visual-flow\nhalt", "Coupled\nflow"), fontsize=6.5)
    ax_b.set_yticks((-3.0, 0.0, 3.0))
    ax_b.set_yticklabels(("\u2212", "0", "+"), fontsize=7.0)
    ax_b.set_ylabel("Illustrative V1 L2/3 \u0394$V_m$", fontsize=7.5, color="black")
    ax_b.set_title(
        f"Mouse V1 L2/3 visuomotor mismatch {_cite(74, 75)}",
        fontsize=7.6, fontweight="bold", pad=8, color="black"
    )

    ax_b.text(
        3.1, 5.35, "Visuomotor mismatch\n(motor + vs visual \u2212)",
        ha="center", va="center", fontsize=6.2, fontweight="bold", color=ORANGE_TXT
    )
    ax_b.text(
        4.85, 3.870, "SST+ disinhibition\n(experience-dependent)",
        ha="center", va="center", fontsize=6.0, color=GREEN_TXT
    )
    ax_b.annotate(
        "", xy=(3.286, 3.936), xytext=(3.715, 3.673),
        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=0.9)
    )

    ax_b.legend(
        loc="lower left", frameon=False, fontsize=6.2,
        handlelength=1.6, borderaxespad=0.3
    )

    fig.text(
        0.97, 0.03, "Illustrative schematic (not raw data)",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 58.1.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.out_dir, "fig58_1_predictive_processing_visuomotor_mismatch")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()