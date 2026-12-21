# FILE: fig56_2_normal_tissue_somatic_mutations_clones.py
"""Figure 56.2 — Somatic mutation accumulation and driver-mutated clones in normal human tissues.

Summary chart drawn for this book from published values cited in Chapter 56.
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import to_rgb

MM = 1.0 / 25.4
SEED = 20261126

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


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(hex_or_rgba):
    r, g, b = to_rgb(hex_or_rgba)
    vals = []
    for c in (r, g, b):
        vals.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    rl, gl, bl = vals
    return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(fg)
    l2 = _rel_lum(bg)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()
    errors = []

    for txt in fig.findobj(match=matplotlib.text.Text):
        s = txt.get_text().strip()
        if not s or not txt.get_visible():
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 for text: {s!r}")

        fg = txt.get_color()
        bbox_patch = txt.get_bbox_patch()
        bg = bbox_patch.get_facecolor() if bbox_patch is not None else "white"
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5 - 1e-3:
            errors.append(f"Low contrast {cr:.2f} for text {s!r} ({fg} on {bg})")

        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            errors.append(
                f"Text out of figure bounds: {s!r} "
                f"({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}) vs ({fig_w},{fig_h})"
            )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure(outdir):
    plt.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
        "font.size": 7.0,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160 * MM, 84 * MM), facecolor="white")

    fig.text(0.012, 0.935, "a", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")
    fig.text(0.475, 0.935, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Age-related somatic mutation rates (mutations / cell / yr)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.155, 0.31, 0.285, 0.56))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    tissues_a = (
        "Haematopoietic\nprogenitors",
        "Endometrial\nglands",
        "Intestine, colon\n& liver stem cells",
    )
    rates_a = (14.0, 29.0, 40.0)
    colors_a = (PURPLE, GREEN, BLUE)
    cites_a = (_cite(125), _cite(49), _cite(47))

    y_pos_a = np.arange(len(tissues_a))
    ax_a.barh(y_pos_a, rates_a, height=0.52, color=colors_a, edgecolor="none")

    for yv, rv, ct in zip(y_pos_a, rates_a, cites_a):
        ax_a.text(
            rv + 1.2, yv,
            f"~{int(rv)}/yr " + ct,
            fontsize=6.3, va="center", ha="left", color="black",
        )

    ax_a.set_yticks(y_pos_a)
    ax_a.set_yticklabels(tissues_a, fontsize=6.5, color="black")
    ax_a.set_xlim(0.0, 62.0)
    ax_a.set_xlabel("Somatic mutations / cell / year", fontsize=7.2, color="black")
    ax_a.set_title("Age-related mutation rates", fontsize=8.0, fontweight="bold", pad=6, color="black")
    ax_a.tick_params(axis="x", labelsize=6.6, colors="black")

    # Callout box below Panel (a) for post-mitotic neurons
    ax_note = fig.add_axes((0.025, 0.04, 0.42, 0.16))
    ax_note.set_xlim(0.0, 10.0)
    ax_note.set_ylim(0.0, 10.0)
    ax_note.axis("off")
    ax_note.add_patch(
        FancyBboxPatch(
            (0.2, 0.8), 9.6, 8.2,
            boxstyle="round,pad=0.2,rounding_size=0.4",
            facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.6,
        )
    )
    ax_note.text(
        5.0, 4.9,
        "Post-mitotic neurons (4 mo-82 yr): constant lifelong\n"
        "accrual comparable to dividing tissues " + _cite(45, 127),
        fontsize=6.2, ha="center", va="center", color="black",
    )

    # ------------------------------------------------------------------
    # Panel (b): Reported driver-mutated cell / clone frequencies (%)
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.620, 0.16, 0.295, 0.72))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    # Ordered bottom-to-top so highest is at top
    labels_b = (
        "Colorectal crypts\n(middle age)",
        "Cirrhotic liver\n(mm-scale clones)",
        "Blood (>65 yr;\n1% under 50)",
        "Bronchus\n(never-smokers)",
        "Bronchus\n(current smokers)",
        "Sun-exposed\nnormal skin",
        "Oesophagus\n(middle age)",
    )
    # Bar extents (for ranges, plot range bar; for thresholds, plot threshold bar)
    lows_b = (0.0, 1.0, 0.0, 4.0, 0.0, 0.0, 0.0)
    highs_b = (1.0, 5.0, 10.0, 14.0, 25.0, 25.0, 50.0)
    colors_b = (GREY_TXT, PURPLE, GREEN, BLUE, RED, ORANGE, RED)
    ann_b = (
        "~1% " + _cite(52),
        "1-5% " + _cite(53),
        "10% " + _cite(48),
        "4-14% " + _cite(46),
        "≥25% " + _cite(46),
        ">25% " + _cite(5),
        ">50% " + _cite(51, 123),
    )

    y_pos_b = np.arange(len(labels_b))
    for yv, lo, hi, col, txt_lbl in zip(y_pos_b, lows_b, highs_b, colors_b, ann_b):
        width = max(hi - lo, 0.8)
        ax_b.barh(yv, width, left=lo, height=0.56, color=col, edgecolor="none")
        ax_b.text(
            hi + 1.8, yv, txt_lbl,
            fontsize=6.2, va="center", ha="left", color="black",
        )

    ax_b.set_yticks(y_pos_b)
    ax_b.set_yticklabels(labels_b, fontsize=6.3, color="black")
    ax_b.set_xlim(0.0, 82.0)
    ax_b.set_xlabel("Cells or clones with driver mutations (%)", fontsize=7.2, color="black")
    ax_b.set_title("Driver-mutated clones in normal tissues", fontsize=8.0, fontweight="bold", pad=6, color="black")
    ax_b.tick_params(axis="x", labelsize=6.6, colors="black")

    fig.text(
        0.805, 0.012,
        "Oesophageal clones approach total replacement\nin extreme old age " + _cite(51),
        fontsize=6.0, ha="center", va="bottom", color=GREY_TXT,
    )

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig56_2_normal_tissue_somatic_mutations_clones")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 56.2.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()