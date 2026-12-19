# FILE: fig53_3_rhizobia_agrobacterium_pangenomes.py
"""Chapter 53, Figure 53.3: Multipartite genomes and mobile gene transfer in rhizobia and Agrobacterium.

Schematic summary diagram drawn from Chapter 53 concepts and cited literature
(refs 40, 55, 67, 68, 69, 96, 98, 99); replicon shapes and transfer diagrams
are conceptual representations rather than scaled genome maps.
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

BLUE = "#1F72AE"
BLUE_TXT = "#165785"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
GREY_TXT = "#595959"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#EEEBF7"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _configure_style():
    plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
    plt.rcParams["font.sans-serif"] = ["Liberation Sans", "DejaVu Sans"]
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["savefig.dpi"] = 300
    plt.rcParams["axes.linewidth"] = 0.5
    plt.rcParams["axes.grid"] = False
    plt.rcParams["font.size"] = 7.0
    plt.rcParams["axes.titlesize"] = 8.0
    plt.rcParams["axes.labelsize"] = 8.0
    plt.rcParams["xtick.labelsize"] = 7.0
    plt.rcParams["ytick.labelsize"] = 7.0
    plt.rcParams["legend.fontsize"] = 6.5
    plt.rcParams["mathtext.fontset"] = "custom"
    plt.rcParams["mathtext.rm"] = "sans"
    plt.rcParams["mathtext.it"] = "sans:italic"
    plt.rcParams["mathtext.bf"] = "sans:bold"
    plt.rcParams["mathtext.default"] = "regular"


def _rel_luminance(rgb):
    r, g, b = rgb

    def _lin(val):
        if val <= 0.03928:
            return val / 12.92
        return ((val + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _blend_over(fg_rgba, bg_rgb):
    fr, fg, fb, fa = fg_rgba
    br, bg, bb = bg_rgb
    return (
        fr * fa + br * (1.0 - fa),
        fg * fa + bg * (1.0 - fa),
        fb * fa + bb * (1.0 - fa),
    )


def _contrast_ratio(fg_color, bg_rgb):
    fg_rgb = _blend_over(mcolors.to_rgba(fg_color), bg_rgb)
    lum_a = _rel_luminance(fg_rgb)
    lum_b = _rel_luminance(bg_rgb)
    hi = max(lum_a, lum_b)
    lo = min(lum_a, lum_b)
    return (hi + 0.05) / (lo + 0.05)


def _estimate_text_bg(txt, ax, renderer):
    base_rgb = (1.0, 1.0, 1.0)
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None:
        fc = bbox_patch.get_facecolor()
        _, _, _, alpha = mcolors.to_rgba(fc)
        if alpha > 0.0:
            return _blend_over(mcolors.to_rgba(fc), base_rgb)
    if ax is None:
        return base_rgb
    box = txt.get_window_extent(renderer=renderer)
    cx = 0.5 * (box.x0 + box.x1)
    cy = 0.5 * (box.y0 + box.y1)
    bg_rgb = base_rgb
    patches_sorted = sorted(ax.patches, key=lambda p: p.get_zorder())
    for patch in patches_sorted:
        if not patch.get_visible() or patch.get_zorder() >= txt.get_zorder():
            continue
        if not patch.get_fill():
            continue
        if bool(patch.contains_point((cx, cy))):
            fc = patch.get_facecolor()
            _, _, _, alpha = mcolors.to_rgba(fc)
            if alpha > 0.0:
                bg_rgb = _blend_over(mcolors.to_rgba(fc), bg_rgb)
    return bg_rgb


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w = fig.bbox.width
    fig_h = fig.bbox.height

    records = []
    errors = []

    def _collect(txt, owner_ax, role):
        if not txt.get_visible():
            return
        label = txt.get_text().strip()
        if not label:
            return
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fs:.2f}) on {role}: {label!r}")
        box = txt.get_window_extent(renderer=renderer)
        if box.width <= 0.0 or box.height <= 0.0:
            return
        margin_px = 2.0
        if (
            box.x0 < margin_px
            or box.y0 < margin_px
            or box.x1 > fig_w - margin_px
            or box.y1 > fig_h - margin_px
        ):
            errors.append(
                f"Text outside figure margin on {role}: {label!r} "
                f"(box=({box.x0:.1f},{box.y0:.1f},{box.x1:.1f},{box.y1:.1f}), "
                f"fig=({fig_w:.1f},{fig_h:.1f}))"
            )
        bg_rgb = _estimate_text_bg(txt, owner_ax, renderer)
        ratio = _contrast_ratio(txt.get_color(), bg_rgb)
        if ratio < 4.5:
            errors.append(
                f"Low contrast ({ratio:.2f}:1 < 4.5) on {role}: {label!r}"
            )
        if owner_ax is not None and owner_ax.axison and role == "ax_text":
            ax_box = owner_ax.get_window_extent(renderer=renderer)
            if (
                box.x0 < ax_box.x0 + 1.0
                or box.x1 > ax_box.x1 - 1.0
                or box.y0 < ax_box.y0 + 1.0
                or box.y1 > ax_box.y1 - 1.0
            ):
                errors.append(
                    f"Annotation crosses data axes frame: {label!r}"
                )
        records.append((f"{role}:{label}", box))

    for txt in fig.texts:
        _collect(txt, None, "fig_text")

    for ax in fig.axes:
        _collect(ax.title, ax, "ax_title")
        _collect(ax.xaxis.label, ax, "x_label")
        _collect(ax.yaxis.label, ax, "y_label")
        for txt in ax.texts:
            _collect(txt, ax, "ax_text")
        if ax.axison:
            xmin, xmax = sorted(ax.get_xlim())
            ymin, ymax = sorted(ax.get_ylim())
            for tick, lbl in zip(ax.get_xticks(), ax.get_xticklabels()):
                if xmin - 1e-6 <= tick <= xmax + 1e-6:
                    _collect(lbl, ax, "x_tick")
            for tick, lbl in zip(ax.get_yticks(), ax.get_yticklabels()):
                if ymin - 1e-6 <= tick <= ymax + 1e-6:
                    _collect(lbl, ax, "y_tick")
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _collect(txt, ax, "legend_text")

    for idx_a, (desc_a, box_a) in enumerate(records):
        for idx_b, (desc_b, box_b) in enumerate(records):
            if idx_b <= idx_a:
                continue
            x_ov = min(box_a.x1, box_b.x1) - max(box_a.x0, box_b.x0)
            y_ov = min(box_a.y1, box_b.y1) - max(box_a.y0, box_b.y0)
            if x_ov > 0.5 and y_ov > 0.5:
                errors.append(
                    f"Text overlap ({x_ov:.1f}x{y_ov:.1f} px): "
                    f"{desc_a!r} vs {desc_b!r}"
                )

    if errors:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _draw_ring(ax, cx, cy, rx, ry, fc, ec, lw=1.3, zorder=3):
    ring = mpatches.Ellipse(
        (cx, cy),
        width=2.0 * rx,
        height=2.0 * ry,
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(ring)
    return ring


def _draw_arc_segment(ax, cx, cy, rx, ry, deg_start, deg_end, color, lw=2.8, zorder=5):
    theta = np.deg2rad(np.linspace(deg_start, deg_end, 60))
    xs = cx + rx * np.cos(theta)
    ys = cy + ry * np.sin(theta)
    ax.plot(xs, ys, color=color, linewidth=lw, solid_capstyle="round", zorder=zorder)


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), dpi=300, facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.934, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.506, 0.934, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.264,
        0.924,
        "Rhizobial multipartite genomes and symbiotic HGT",
        fontsize=7.7,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )
    fig.text(
        0.754,
        0.924,
        r"$\mathit{Agrobacterium}$ C58 genome and Ti/Ri plasmid lineages",
        fontsize=7.7,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )

    # ------------------------------------------------------------------
    # Panel (a): Rhizobia multipartite genomes, symbiosis island & plasmids
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.020, 0.045, 0.466, 0.840))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    # Top card: Multipartite architecture & 500-kb M. loti symbiosis island (refs 40, 67, 96)
    card_a1 = mpatches.FancyBboxPatch(
        (0.16, 5.20),
        9.68,
        4.55,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_a.add_patch(card_a1)

    ax_a.text(
        5.0,
        9.32,
        "Multipartite architecture (~10% of bacteria "
        + _cite(67)
        + ") & symbiosis island",
        fontsize=6.35,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # Donor chromosome ring (M. loti ICMP3153) with 500-kb orange symbiosis island
    _draw_ring(ax_a, 1.82, 7.38, 1.24, 0.94, BLUE_BG, BLUE, lw=1.35, zorder=3)
    _draw_arc_segment(ax_a, 1.82, 7.38, 1.24, 0.94, -30.0, 44.0, ORANGE, lw=3.0, zorder=5)
    ax_a.text(
        1.82,
        7.40,
        r"$\mathit{M.\ loti}$" + "\nICMP3153",
        fontsize=6.1,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )

    # Recipient chromosome ring (>=3 non-symbiotic mesorhizobia) with phe-tRNA insertion
    _draw_ring(ax_a, 8.18, 7.38, 1.28, 0.94, GREEN_BG, GREEN, lw=1.35, zorder=3)
    _draw_arc_segment(ax_a, 8.18, 7.38, 1.28, 0.94, 142.0, 218.0, ORANGE, lw=3.0, zorder=5)
    ax_a.text(
        8.22,
        7.40,
        "Non-symbiotic\nmesorhizobia",
        fontsize=6.0,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=6,
    )

    # Horizontal transfer arrow across middle
    ax_a.annotate(
        "",
        xy=(6.70, 7.42),
        xytext=(3.24, 7.42),
        arrowprops=dict(arrowstyle="->", color=ORANGE_TXT, lw=1.35),
        zorder=5,
    )
    ax_a.text(
        5.0,
        8.12,
        "500-kb island transfer " + _cite(96),
        fontsize=6.15,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_a.text(
        5.0,
        6.66,
        r"Integrates at $\mathit{phe}$-tRNA" + "\n(>=3 genomic species)",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        zorder=6,
    )

    ax_a.text(
        5.0,
        5.62,
        "Mobile packages convert soil bacteria across ~12 genera " + _cite(40),
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # Bottom card: Sinorhizobium replicon differentiation & plasmid transfer (refs 68, 69)
    card_a2 = mpatches.FancyBboxPatch(
        (0.16, 0.22),
        9.68,
        4.60,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_a.add_patch(card_a2)

    ax_a.text(
        5.0,
        4.42,
        r"$\mathit{Sinorhizobium}$ replicon roles " + _cite(68) + " & plasmid HGT " + _cite(69),
        fontsize=6.35,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # Three clean rings with replicon labels inside and functional roles neatly below
    _draw_ring(ax_a, 1.72, 3.30, 0.80, 0.56, "white", GREY_TXT, lw=1.25, zorder=3)
    ax_a.text(1.72, 3.30, "Chr.", fontsize=6.3, fontweight="bold", color=GREY_TXT, ha="center", va="center", zorder=5)
    ax_a.text(1.72, 2.22, "Core\nbackbone", fontsize=6.0, color=GREY_TXT, ha="center", va="center", zorder=5)

    _draw_ring(ax_a, 5.00, 3.30, 0.88, 0.58, BLUE_BG, BLUE, lw=1.35, zorder=3)
    ax_a.text(5.00, 3.30, "pSymB", fontsize=6.3, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(5.00, 2.22, "Positive-selection\nhotspot", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)

    _draw_ring(ax_a, 8.28, 3.30, 0.88, 0.58, ORANGE_BG, ORANGE, lw=1.35, zorder=3)
    ax_a.text(8.28, 3.30, "pSymA", fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(8.28, 2.22, "Structural fluidity\n& new functions", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)

    ax_a.text(
        5.0,
        1.26,
        r"14 $\mathit{S.\ meliloti}$ strains: distinct pSymB vs pSymA evolution " + _cite(68),
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_a.text(
        5.0,
        0.62,
        r"12 $\mathit{S.\ medicae}$ vs 32 $\mathit{S.\ meliloti}$: transfer confined to plasmids "
        + _cite(69),
        fontsize=6.05,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel (b): Agrobacterium tumefaciens C58 genome & Ti/Ri survey
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.045, 0.466, 0.840))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    # Top card: A. tumefaciens C58 5.67-Mb multipartite genome & G8 islands (refs 55, 99)
    card_b1 = mpatches.FancyBboxPatch(
        (0.16, 5.20),
        9.68,
        4.55,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(card_b1)

    ax_b.text(
        5.0,
        9.32,
        r"$\mathit{A.\ tumefaciens}$ C58 (5.67 Mb) & genomovar-G8 islands " + _cite(55, 99),
        fontsize=6.35,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # 1. Circular chromosome
    _draw_ring(ax_b, 1.50, 7.62, 0.94, 0.82, BLUE_BG, BLUE, lw=1.4, zorder=3)
    ax_b.text(
        1.50,
        7.62,
        "Circular\nchr.",
        fontsize=6.15,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # 2. Linear chromosome bar with 6 genomic-island markers (6 of 7 G8 islands)
    lin_bar = mpatches.FancyBboxPatch(
        (3.05, 7.42),
        3.50,
        0.42,
        boxstyle="round,pad=0.04,rounding_size=0.12",
        facecolor=GREEN_BG,
        edgecolor=GREEN,
        linewidth=1.3,
        zorder=3,
    )
    ax_b.add_patch(lin_bar)
    island_xs = (3.34, 3.86, 4.40, 4.94, 5.48, 6.06)
    for ix in island_xs:
        isl = mpatches.Rectangle(
            (ix, 7.44), 0.22, 0.38, facecolor=RED, edgecolor="none", alpha=0.88, zorder=4
        )
        ax_b.add_patch(isl)
    ax_b.text(
        4.80,
        8.36,
        "Linear chr. (6 of 7 G8 islands)",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        4.80,
        6.92,
        "196 G8 genes in 25 strains",
        fontsize=6.0,
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # 3. Two distinct plasmids cleanly separated
    _draw_ring(ax_b, 7.82, 7.62, 0.56, 0.46, ORANGE_BG, ORANGE, lw=1.25, zorder=3)
    _draw_ring(ax_b, 9.04, 7.62, 0.52, 0.44, PURPLE_BG, PURPLE, lw=1.25, zorder=3)
    ax_b.text(
        8.43,
        8.42,
        "2 plasmids",
        fontsize=6.1,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    ax_b.text(
        5.0,
        6.22,
        r"Extensive orthology & colinearity with $\mathit{S.\ meliloti}$ " + _cite(99),
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        5.0,
        5.58,
        r"Genomovar-G8 islands support naming $\mathit{Agrobacterium\ fabrum}$ " + _cite(55),
        fontsize=6.05,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # Bottom card: 80-year Agrobacterium Ti/Ri plasmid survey (ref 98)
    card_b2 = mpatches.FancyBboxPatch(
        (0.16, 0.22),
        9.68,
        4.60,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(card_b2)

    ax_b.text(
        5.0,
        4.40,
        r"80-year $\mathit{Agrobacterium}$ collection: Ti and Ri plasmids " + _cite(98),
        fontsize=6.35,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    bb_specs = (
        (0.60, 2.45, BLUE_BG, BLUE, BLUE_TXT, "Backbone 1"),
        (3.78, 2.45, GREEN_BG, GREEN, GREEN_TXT, "Backbone 2"),
        (6.96, 2.45, PURPLE_BG, PURPLE, PURPLE, "Backbone 3"),
    )
    for bx, bw, fc, ec, tc, blbl in bb_specs:
        box = mpatches.FancyBboxPatch(
            (bx, 2.95),
            bw,
            0.84,
            boxstyle="round,pad=0.06,rounding_size=0.18",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.0,
            zorder=3,
        )
        ax_b.add_patch(box)
        ax_b.text(
            bx + 0.5 * bw,
            3.37,
            blbl,
            fontsize=6.15,
            fontweight="bold",
            color=tc,
            ha="center",
            va="center",
            zorder=5,
        )

    _draw_ring(ax_b, 3.35, 1.72, 0.92, 0.44, RED_BG, RED, lw=1.35, zorder=3)
    ax_b.text(
        3.35,
        1.72,
        "Ti lineage",
        fontsize=6.1,
        fontweight="bold",
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    _draw_ring(ax_b, 6.65, 1.72, 0.92, 0.44, ORANGE_BG, ORANGE, lw=1.35, zorder=3)
    ax_b.text(
        6.65,
        1.72,
        "Ri lineage",
        fontsize=6.1,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    arrow_pairs = (
        ((2.90, 2.16), (1.90, 2.90), RED_TXT),
        ((3.75, 2.16), (4.70, 2.90), RED_TXT),
        ((6.25, 2.16), (5.30, 2.90), ORANGE_TXT),
        ((7.10, 2.16), (8.10, 2.90), ORANGE_TXT),
    )
    for start_pt, end_pt, acol in arrow_pairs:
        ax_b.annotate(
            "",
            xy=end_pt,
            xytext=start_pt,
            arrowprops=dict(arrowstyle="->", color=acol, lw=1.0),
            zorder=4,
        )

    ax_b.text(
        5.0,
        0.74,
        "Few oncogenic Ti/Ri lineages despite high recombination;\n"
        "plant production systems shape spread across backbones " + _cite(98),
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig53_3_rhizobia_agrobacterium_pangenomes")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 53.3 (rhizobia and Agrobacterium multipartite pangenomes)."
    )
    parser.add_argument(
        "out_dir",
        nargs="?",
        default=".",
        help="Directory for PNG and SVG outputs.",
    )
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()