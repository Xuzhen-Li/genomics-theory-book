# fig58_3_drosophila_connectome_constrained_models.py
"""Figure 58.3: Whole-brain and regional connectomes of Drosophila melanogaster.

Illustrative schematic drawn for this book from chapter concepts and cited
literature (refs 1, 48, 53, 85, 86; not raw empirical data).
"""

import argparse
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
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
    # Panel (a): Adult Drosophila melanogaster whole-brain & regional connectome
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.02, 0.05, 0.46, 0.85))
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.axis("off")

    ax_a.text(
        0.50, 0.97, "Adult $\\it{Drosophila\\ melanogaster}$ connectome",
        ha="center", va="top", fontsize=7.6, fontweight="bold", color="black"
    )

    # Outer container: Whole-brain wiring diagram
    _draw_box(ax_a, 0.04, 0.11, 0.92, 0.78, GREY_LIGHT, GREY_BAND, lw=0.9, radius=0.03)
    ax_a.text(
        0.50, 0.845, f"Complete adult female whole-brain wiring diagram {_cite(53)}",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color="#222222", zorder=3
    )

    # Key whole-brain metrics row
    _draw_box(ax_a, 0.08, 0.66, 0.40, 0.13, BLUE_BG, BLUE, lw=0.8, radius=0.02)
    ax_a.text(0.28, 0.745, "139,255", ha="center", va="center", fontsize=8.0, fontweight="bold", color=BLUE, zorder=3)
    ax_a.text(0.28, 0.69, "reconstructed neurons", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    _draw_box(ax_a, 0.52, 0.66, 0.40, 0.13, GREEN_BG, GREEN, lw=0.8, radius=0.02)
    ax_a.text(0.72, 0.745, "5 \u00d7 10\u2077", ha="center", va="center", fontsize=8.0, fontweight="bold", color=GREEN_TXT, zorder=3)
    ax_a.text(0.72, 0.69, "chemical synapses", ha="center", va="center", fontsize=6.1, color="#222222", zorder=3)

    # Central brain box
    _draw_box(ax_a, 0.08, 0.40, 0.84, 0.21, "white", PURPLE, lw=0.9, radius=0.022)
    ax_a.text(
        0.50, 0.565, f"Central brain connectome {_cite(1)}",
        ha="center", va="center", fontsize=6.7, fontweight="bold", color=PURPLE, zorder=3
    )
    ax_a.text(
        0.50, 0.47, "Defined cell types & compartments linked to genetic\nreagents (mushroom body, central complex, hubs)",
        ha="center", va="center", fontsize=6.1, color="#222222", zorder=3
    )

    # Rich-club organisation box with mini hub schematic
    _draw_box(ax_a, 0.08, 0.15, 0.84, 0.20, ORANGE_BG, ORANGE, lw=0.9, radius=0.022)
    ax_a.text(
        0.60, 0.30, f"Rich-club organisation (30%) {_cite(48)}",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=ORANGE_TXT, zorder=3
    )
    ax_a.text(
        0.60, 0.21, "Densely interconnected hub neurons\nlinking sensory & motor pathways",
        ha="center", va="center", fontsize=6.1, color="#222222", zorder=3
    )

    # Mini rich-club node cluster on left of orange box
    hub_coords = ((0.16, 0.28), (0.24, 0.29), (0.20, 0.20))
    for i_idx, (hx1, hy1) in enumerate(hub_coords):
        for j_idx, (hx2, hy2) in enumerate(hub_coords):
            if j_idx > i_idx:
                ax_a.plot((hx1, hx2), (hy1, hy2), color=ORANGE_TXT, linewidth=1.0, zorder=3)
    for hx, hy in hub_coords:
        ax_a.add_patch(Circle((hx, hy), 0.018, facecolor=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.7, zorder=4))

    ax_a.text(
        0.96, 0.01, f"Connectome summary {_cite(1, 48, 53)}",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    # ------------------------------------------------------------------
    # Panel (b): Connectome-constrained functional models
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.52, 0.05, 0.46, 0.85))
    ax_b.set_xlim(0.0, 1.0)
    ax_b.set_ylim(0.0, 1.0)
    ax_b.axis("off")

    ax_b.text(
        0.50, 0.97, "Connectome-constrained models",
        ha="center", va="top", fontsize=7.6, fontweight="bold", color="black"
    )

    # Top input box
    _draw_box(ax_b, 0.08, 0.72, 0.84, 0.17, GREY_LIGHT, GREY_BAND, lw=0.85)
    ax_b.text(
        0.50, 0.84, f"Synaptic wiring + neurotransmitter identity {_cite(1, 53)}",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color="#222222", zorder=3
    )
    ax_b.text(
        0.50, 0.765, "Structural constraints from EM connectomes",
        ha="center", va="center", fontsize=6.1, color="#444444", zorder=3
    )

    # Branching arrows down to two model boxes
    _draw_arrow(ax_b, (0.28, 0.72), (0.26, 0.62), BLUE, lw=1.2)
    _draw_arrow(ax_b, (0.72, 0.72), (0.74, 0.62), GREEN, lw=1.2)

    # Left model: Whole-brain LIF model
    _draw_box(ax_b, 0.04, 0.35, 0.44, 0.27, BLUE_BG, BLUE, lw=0.9)
    ax_b.text(
        0.26, 0.57, f"Whole-brain LIF model {_cite(85)}",
        ha="center", va="center", fontsize=6.4, fontweight="bold", color=BLUE, zorder=3
    )
    ax_b.text(
        0.26, 0.455, "Leaky integrate-and-fire\nnetwork predicts feeding\n& grooming circuits",
        ha="center", va="center", fontsize=6.1, color="#222222", zorder=3
    )

    # Right model: 64-cell-type optic lobe model
    _draw_box(ax_b, 0.52, 0.35, 0.44, 0.27, GREEN_BG, GREEN, lw=0.9)
    ax_b.text(
        0.74, 0.57, f"Optic lobe model {_cite(86)}",
        ha="center", va="center", fontsize=6.4, fontweight="bold", color=GREEN_TXT, zorder=3
    )
    ax_b.text(
        0.74, 0.455, "64-cell-type visual model\npredicts motion responses\nacross pathways",
        ha="center", va="center", fontsize=6.1, color="#222222", zorder=3
    )

    # Arrows to experimental validation box
    _draw_arrow(ax_b, (0.26, 0.35), (0.34, 0.26), BLUE, lw=1.2)
    _draw_arrow(ax_b, (0.74, 0.35), (0.66, 0.26), GREEN, lw=1.2)

    # Bottom validation box
    _draw_box(ax_b, 0.06, 0.10, 0.88, 0.16, RED_BG, RED, lw=0.9)
    ax_b.text(
        0.50, 0.215, "Experimental validation",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=RED_TXT, zorder=3
    )
    ax_b.text(
        0.50, 0.145, "Optogenetic perturbation (feeding/grooming) &\nagreement with 26 optic-lobe studies",
        ha="center", va="center", fontsize=6.1, color="#222222", zorder=3
    )

    ax_b.text(
        0.96, 0.01, f"Model validation schematic {_cite(85, 86)}",
        ha="right", va="bottom", fontsize=6.0, color=GREY_TXT
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 58.3.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.out_dir, "fig58_3_drosophila_connectome_constrained_models")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()