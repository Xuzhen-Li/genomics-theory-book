# FILE: fig53_4_expanded_tree_of_life_uncultured.py
"""Chapter 53, Figure 53.4: Expanded tree of life incorporating uncultivated lineages.

Schematic phylogeny and topology comparison drawn from Chapter 53 concepts and
cited literature (refs 56, 60, 79, 83, 104, 120); branch lengths and clade
wedges are conceptual rather than raw evolutionary distances.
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


def _draw_wedge(ax, x_tip, y_tip, x_end, y_lo, y_hi, fc, ec, lw=1.1, zorder=3):
    verts = ((x_tip, y_tip), (x_end, y_hi), (x_end, y_lo))
    poly = mpatches.Polygon(verts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(poly)


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), dpi=300, facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.934, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.506, 0.934, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.260,
        0.924,
        "Expanded tree of life with uncultivated taxa " + _cite(56, 60, 83),
        fontsize=7.6,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )
    fig.text(
        0.754,
        0.924,
        "Competing deep placements and taxonomic revisions",
        fontsize=7.6,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )

    # ------------------------------------------------------------------
    # Panel (a): Schematic expanded tree of life + MAG diversity summary
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.020, 0.045, 0.466, 0.840))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    tree_card = mpatches.FancyBboxPatch(
        (0.16, 2.38),
        9.68,
        7.35,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor="white",
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_a.add_patch(tree_card)

    # Root stem and domain split positioned with generous right-side label space
    ax_a.plot((0.42, 0.92), (5.55, 5.55), color=BLACK, lw=1.35, zorder=3)
    ax_a.plot((0.92, 0.92), (3.85, 7.25), color=BLACK, lw=1.35, zorder=3)

    # Domain Bacteria branch
    ax_a.plot((0.92, 2.15), (7.25, 7.25), color=BLUE, lw=1.45, zorder=3)
    ax_a.plot((2.15, 2.15), (6.05, 8.20), color=BLUE, lw=1.3, zorder=3)
    ax_a.text(
        1.48,
        7.68,
        "Bacteria",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # Prominent CPR radiation wedge (>35 phyla, >15% of Bacteria)
    ax_a.plot((2.15, 2.55), (8.20, 8.20), color=ORANGE, lw=1.3, zorder=3)
    _draw_wedge(ax_a, 2.55, 8.20, 4.65, 7.12, 9.40, ORANGE_BG, ORANGE, lw=1.2, zorder=3)
    for y_ray in np.linspace(7.35, 9.18, 7):
        ax_a.plot((2.62, 4.58), (8.20, y_ray), color=ORANGE, lw=0.45, alpha=0.55, zorder=3)
    ax_a.text(
        4.92,
        8.76,
        "Candidate phyla radiation (CPR)",
        fontsize=6.2,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=5,
    )
    ax_a.text(
        4.92,
        7.82,
        ">35 phyla lacking isolates;\n>15% of Bacteria (8 complete,\n789 draft genomes) " + _cite(60),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )

    # Other Bacterial phyla wedge
    ax_a.plot((2.15, 2.55), (6.05, 6.05), color=BLUE, lw=1.25, zorder=3)
    _draw_wedge(ax_a, 2.55, 6.05, 4.65, 5.45, 6.62, BLUE_BG, BLUE, lw=1.1, zorder=3)
    ax_a.text(
        4.92,
        6.05,
        "Other bacterial phyla",
        fontsize=6.15,
        fontweight="bold",
        color=BLUE_TXT,
        ha="left",
        va="center",
        zorder=5,
    )

    # Archaea & Eukaryotes branch
    ax_a.plot((0.92, 2.15), (3.85, 3.85), color=PURPLE, lw=1.45, zorder=3)
    ax_a.plot((2.15, 2.15), (2.92, 4.78), color=PURPLE, lw=1.3, zorder=3)
    ax_a.text(
        1.48,
        3.40,
        "Archaea",
        fontsize=6.2,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=5,
    )

    # DPANN archaea wedge
    ax_a.plot((2.15, 2.55), (4.78, 4.78), color=PURPLE, lw=1.2, zorder=3)
    _draw_wedge(ax_a, 2.55, 4.78, 4.65, 4.46, 5.10, PURPLE_BG, PURPLE, lw=1.05, zorder=3)
    ax_a.text(
        4.92,
        4.78,
        "DPANN archaea",
        fontsize=6.15,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="center",
        zorder=5,
    )

    # Other Archaea wedge
    ax_a.plot((2.15, 2.55), (3.85, 3.85), color=GREY_TXT, lw=1.1, zorder=3)
    _draw_wedge(ax_a, 2.55, 3.85, 4.65, 3.58, 4.12, GREY_LIGHT, GREY_TXT, lw=0.95, zorder=3)
    ax_a.text(
        4.92,
        3.85,
        "Other Archaea",
        fontsize=6.1,
        color=GREY_TXT,
        ha="left",
        va="center",
        zorder=5,
    )

    # Asgard archaea + Eukaryotes wedge
    ax_a.plot((2.15, 2.55), (2.92, 2.92), color=GREEN, lw=1.25, zorder=3)
    _draw_wedge(ax_a, 2.55, 2.92, 4.65, 2.60, 3.24, GREEN_BG, GREEN, lw=1.1, zorder=3)
    ax_a.plot((3.60, 4.65), (2.78, 2.78), color=RED, lw=1.35, zorder=4)
    ax_a.text(
        4.92,
        2.92,
        "Asgard archaea + Eukaryotes",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=5,
    )

    # Bottom expansion summary card (refs 56, 83)
    exp_card = mpatches.FancyBboxPatch(
        (0.16, 0.22),
        9.68,
        1.82,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_a.add_patch(exp_card)

    ax_a.text(
        5.0,
        1.56,
        ">1,000 uncultivated & little-known genomes expanded tree " + _cite(56),
        fontsize=6.1,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_a.text(
        5.0,
        0.74,
        "7,903 MAGs (>=50% complete; >1,500 metagenomes): >30% diversity\n"
        "gain (+17 bacterial and +3 archaeal candidate phyla) " + _cite(83),
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel (b): Three stacked topology / taxonomic comparison cards
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.045, 0.466, 0.840))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    # --- Card 1: Sampling & composition sensitivity (ref 79) ---
    c1 = mpatches.FancyBboxPatch(
        (0.16, 6.72),
        9.68,
        3.02,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(c1)

    ax_b.plot((0.45, 0.96), (8.22, 8.22), color=BLACK, lw=1.15, zorder=3)
    ax_b.plot((0.96, 0.96), (7.38, 8.95), color=BLACK, lw=1.15, zorder=3)
    ax_b.plot((0.96, 1.56), (8.95, 8.95), color=BLUE, lw=1.15, zorder=3)
    ax_b.plot((1.56, 1.56), (8.55, 9.28), color=BLUE, lw=1.1, zorder=3)
    ax_b.plot((1.56, 2.12), (9.28, 9.28), color=BLUE, lw=1.1, zorder=3)
    ax_b.plot((1.56, 2.12), (8.55, 8.55), color=ORANGE, lw=1.35, zorder=4)
    ax_b.plot((0.96, 2.12), (7.38, 7.38), color=PURPLE, lw=1.2, linestyle="--", zorder=4)

    ax_b.text(2.26, 9.28, "Terrabacteria", fontsize=6.05, fontweight="bold", color=BLUE_TXT, ha="left", va="center", zorder=5)
    ax_b.text(2.26, 8.55, "Patescibacteria", fontsize=6.05, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=5)
    ax_b.text(2.26, 7.38, "Basal DPANN?", fontsize=6.05, fontweight="bold", color=PURPLE, ha="left", va="center", zorder=5)

    ax_b.text(
        5.22,
        9.18,
        "Taxon-sampling sensitivity " + _cite(79),
        fontsize=6.25,
        fontweight="bold",
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )
    ax_b.text(
        5.22,
        8.05,
        "Uneven sampling shifts\ntopology: Patescibacteria\nwithin Terrabacteria; basal\nDPANN may be artefact",
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )

    # --- Card 2: GTDB rank normalization & CPR amalgamation (ref 104) ---
    c2 = mpatches.FancyBboxPatch(
        (0.16, 3.47),
        9.68,
        2.95,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(c2)

    cpr_stack = mpatches.FancyBboxPatch(
        (0.45, 4.18),
        1.72,
        1.52,
        boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=1.0,
        zorder=3,
    )
    ax_b.add_patch(cpr_stack)
    ax_b.text(
        1.31,
        4.94,
        ">35 CPR\nphyla",
        fontsize=6.1,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    ax_b.annotate(
        "",
        xy=(3.02, 4.94),
        xytext=(2.30, 4.94),
        arrowprops=dict(arrowstyle="->", color=BLUE_TXT, lw=1.3),
        zorder=4,
    )

    gtdb_pill = mpatches.FancyBboxPatch(
        (3.14, 4.30),
        1.76,
        1.28,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=1.05,
        zorder=3,
    )
    ax_b.add_patch(gtdb_pill)
    ax_b.text(
        4.02,
        4.94,
        "1 phylum\n(GTDB)",
        fontsize=6.1,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    ax_b.text(
        5.22,
        5.86,
        "GTDB taxonomy revision " + _cite(104),
        fontsize=6.25,
        fontweight="bold",
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )
    ax_b.text(
        5.22,
        4.74,
        "Revised 58% of 94,759\nbacterial genomes into\n99 phyla; amalgamated\nCPR into one phylum",
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )

    # --- Card 3: Eukaryotes nested inside Asgard archaea (ref 120) ---
    c3 = mpatches.FancyBboxPatch(
        (0.16, 0.22),
        9.68,
        2.95,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(c3)

    ax_b.plot((0.45, 0.98), (1.70, 1.70), color=GREEN, lw=1.25, zorder=3)
    ax_b.plot((0.98, 0.98), (0.88, 2.38), color=GREEN, lw=1.2, zorder=3)
    ax_b.plot((0.98, 2.12), (0.88, 0.88), color=GREEN, lw=1.15, zorder=3)
    ax_b.plot((0.98, 1.56), (2.38, 2.38), color=GREEN, lw=1.25, zorder=3)
    ax_b.plot((1.56, 1.56), (1.92, 2.74), color=GREEN, lw=1.2, zorder=3)
    ax_b.plot((1.56, 2.12), (2.74, 2.74), color=GREEN, lw=1.2, zorder=3)
    ax_b.plot((1.56, 2.12), (1.92, 1.92), color=RED, lw=1.45, zorder=4)
    ax_b.scatter((2.12,), (1.92,), color=RED, s=14.0, zorder=5)

    ax_b.text(2.26, 2.74, "Hodarchaeales", fontsize=6.05, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=5)
    ax_b.text(2.26, 1.92, "Eukaryotes", fontsize=6.15, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=5)
    ax_b.text(2.26, 0.88, "Other Asgard", fontsize=6.05, color=GREY_TXT, ha="left", va="center", zorder=5)

    ax_b.text(
        5.22,
        2.62,
        "Asgard sister clade " + _cite(120),
        fontsize=6.25,
        fontweight="bold",
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )
    ax_b.text(
        5.22,
        1.52,
        "Eukaryotes nest inside\nAsgard archaea as sister\nto Hodarchaeales within\nHeimdallarchaeia",
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        zorder=5,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig53_4_expanded_tree_of_life_uncultured")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 53.4 (expanded tree of life and competing deep placements)."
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