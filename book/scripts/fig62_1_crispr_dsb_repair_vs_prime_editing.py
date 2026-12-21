"""Figure 62.1: CRISPR-Cas9 double-strand break formation and repair outcomes vs. prime editing.

Schematic diagram drawn for this book from chapter concepts and cited literature
(refs 3, 8, 23, 26, 32); not raw empirical data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyBboxPatch, Polygon


MM = 1.0 / 25.4
BLUE = "#1F72AE"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#555555"
GREY_DARK = "#222222"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(hex_or_rgb):
    r, g, b = to_rgb(hex_or_rgb)
    vals = []
    for c in (r, g, b):
        if c <= 0.03928:
            vals.append(c / 12.92)
        else:
            vals.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(fg)
    l2 = _rel_lum(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    for txt in fig.findobj(match=matplotlib.text.Text):
        if not txt.get_visible():
            continue
        s = txt.get_text().strip()
        if not s:
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            raise ValueError(f"Font size {fs:.2f} < 6.0 for text: {s!r}")

        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            if fc is not None:
                r, g, b, a = fc
                if a > 0.5:
                    bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            raise ValueError(f"Low contrast {cr:.2f} for text {s!r} ({fg} on {bg})")

        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            raise ValueError(
                f"Text out of figure bounds ({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}) "
                f"in ({fig_w:.1f},{fig_h:.1f}): {s!r}"
            )

    fig.savefig(path_noext + ".png", dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(path_noext + ".svg", bbox_inches="tight", pad_inches=0.15)


def build_figure():
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
            "axes.linewidth": 0.5,
            "axes.grid": False,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 84 * MM), facecolor="white")

    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)
    fig.text(0.510, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)

    # Panel (a): CRISPR-Cas9 DSB formation schematic
    ax_a = fig.add_axes((0.025, 0.05, 0.455, 0.86))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    ax_a.text(
        5.0,
        9.65,
        f"CRISPR-Cas9 DSB formation {_cite(8, 26)}",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=GREY_DARK,
    )

    # Cas9 enzyme housing
    cas9_box = FancyBboxPatch(
        (1.3, 3.0),
        7.4,
        5.4,
        boxstyle="round,pad=0.25,rounding_size=0.6",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=1.0,
        zorder=1,
    )
    ax_a.add_patch(cas9_box)
    ax_a.text(
        2.1,
        7.95,
        "Cas9 nuclease",
        ha="left",
        va="center",
        fontsize=7.0,
        fontweight="bold",
        color=BLUE,
        zorder=3,
    )

    # Non-target DNA strand (top, 5' -> 3')
    ax_a.plot((0.3, 2.2), (6.1, 6.1), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.plot((2.2, 3.0, 6.6, 7.2), (6.1, 7.0, 7.0, 6.1), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.plot((7.2, 9.7), (6.1, 6.1), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.text(0.35, 6.45, "5'", fontsize=6.5, color=GREY_TXT, ha="left", va="bottom")
    ax_a.text(9.65, 6.45, "3'", fontsize=6.5, color=GREY_TXT, ha="right", va="bottom")
    ax_a.text(4.8, 7.28, "Non-target strand", fontsize=6.2, color=GREY_DARK, ha="center", va="bottom")

    # Target DNA strand (bottom, 3' -> 5')
    ax_a.plot((0.3, 2.2), (4.6, 4.6), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.plot((2.2, 3.0, 6.6, 7.2), (4.6, 3.9, 3.9, 4.6), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.plot((7.2, 9.7), (4.6, 4.6), color=GREY_DARK, lw=1.6, zorder=2)
    ax_a.text(0.35, 4.25, "3'", fontsize=6.5, color=GREY_TXT, ha="left", va="top")
    ax_a.text(9.65, 4.25, "5'", fontsize=6.5, color=GREY_TXT, ha="right", va="top")
    ax_a.text(4.8, 3.55, "Target DNA strand", fontsize=6.2, color=GREY_DARK, ha="center", va="top")

    # Guide RNA (sgRNA) paired with target strand
    ax_a.plot((3.1, 6.5), (4.55, 4.55), color=PURPLE, lw=2.0, zorder=3)
    ax_a.plot((3.1, 2.3, 2.3), (4.55, 5.2, 5.7), color=PURPLE, lw=1.6, zorder=3)
    for x_bp in (3.4, 3.9, 4.4, 4.9, 5.4, 5.9, 6.3):
        ax_a.plot((x_bp, x_bp), (3.95, 4.50), color=PURPLE, lw=0.7, alpha=0.8, zorder=2)
    ax_a.text(4.8, 4.80, "Guide RNA (sgRNA)", fontsize=6.5, fontweight="bold", color=PURPLE, ha="center", va="bottom", zorder=4)

    # PAM box
    pam_box = FancyBboxPatch(
        (7.35, 4.25),
        1.15,
        2.2,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=1.1,
        zorder=4,
    )
    ax_a.add_patch(pam_box)
    ax_a.text(7.925, 5.35, "PAM", fontsize=6.8, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)

    # RuvC and HNH cleavage triangles
    tri_ruvc = Polygon(((5.65, 6.85), (5.45, 6.42), (5.85, 6.42)), closed=True, facecolor=RED, edgecolor=RED, zorder=5)
    ax_a.add_patch(tri_ruvc)
    ax_a.text(5.30, 6.55, "RuvC", fontsize=6.5, fontweight="bold", color=RED_TXT, ha="right", va="center", zorder=5)

    tri_hnh = Polygon(((5.65, 3.98), (5.45, 4.38), (5.85, 4.38)), closed=True, facecolor=RED, edgecolor=RED, zorder=5)
    ax_a.add_patch(tri_hnh)
    ax_a.text(6.42, 5.25, "HNH", fontsize=6.5, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=5)

    # Bottom summary box
    dsb_box = FancyBboxPatch(
        (0.5, 0.45),
        9.0,
        1.75,
        boxstyle="round,pad=0.15,rounding_size=0.25",
        facecolor=GREY_BG,
        edgecolor="#CCCCCC",
        linewidth=0.7,
        zorder=2,
    )
    ax_a.add_patch(dsb_box)
    ax_a.text(
        5.0,
        1.32,
        "RuvC and HNH nick opposite strands\n→ Double-strand break (DSB) adjacent to PAM",
        ha="center",
        va="center",
        fontsize=6.5,
        color=GREY_DARK,
        linespacing=1.35,
    )

    # Panel (b): Repair outcomes vs. break-free prime editing
    ax_b = fig.add_axes((0.520, 0.05, 0.460, 0.86))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    ax_b.text(
        5.0,
        9.65,
        "DSB repair vs. break-free prime editing",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=GREY_DARK,
    )

    cards = (
        (
            6.55,
            2.15,
            RED_BG,
            RED,
            RED_TXT,
            f"1. NHEJ (DSB, no template) {_cite(23, 26)}",
            "Template-free ligation yields sequence-dependent\nsmall insertions and deletions (indels).",
        ),
        (
            3.85,
            2.15,
            BLUE_BG,
            BLUE,
            BLUE,
            f"2. HDR (DSB + donor template) {_cite(26)}",
            "Homology-directed repair copies precise\nchanges from an exogenous or homologous template.",
        ),
        (
            1.15,
            2.15,
            GREEN_BG,
            GREEN,
            GREEN_TXT,
            f"3. Prime editing (break-free) {_cite(3, 32)}",
            "Cas9 nickase-RT fusion + pegRNA writes all 12\npoint mutations & small indels; no DSB or donor.",
        ),
    )

    for y0, h, bg_col, edge_col, title_col, heading, body in cards:
        box = FancyBboxPatch(
            (0.3, y0),
            9.4,
            h,
            boxstyle="round,pad=0.14,rounding_size=0.28",
            facecolor=bg_col,
            edgecolor=edge_col,
            linewidth=0.95,
            zorder=2,
        )
        ax_b.add_patch(box)
        ax_b.text(
            0.65,
            y0 + h - 0.35,
            heading,
            ha="left",
            va="top",
            fontsize=6.8,
            fontweight="bold",
            color=title_col,
            zorder=3,
        )
        ax_b.text(
            0.65,
            y0 + 0.32,
            body,
            ha="left",
            va="bottom",
            fontsize=6.2,
            color=GREY_DARK,
            linespacing=1.3,
            zorder=3,
        )

    ax_b.text(
        5.0,
        0.35,
        "Schematic summary from chapter text (not empirical data).",
        ha="center",
        va="center",
        fontsize=6.0,
        fontstyle="italic",
        color=GREY_TXT,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 62.1.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory.")
    args = parser.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.outdir, "fig62_1_crispr_dsb_repair_vs_prime_editing")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()