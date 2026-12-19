# FILE: fig53_1_ani_recombination_discontinuities.py
"""Chapter 53, Figure 53.1: Genome-identity gaps and recombination discontinuities.

Illustrative schematic and summary diagram drawn from Chapter 53 concepts and
cited literature (refs 14, 21, 50); density curves and population layouts are
schematic representations rather than raw empirical distributions.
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


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), dpi=300, facecolor="white")

    # Panel letters aligned on a shared baseline
    fig.text(0.012, 0.932, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.506, 0.932, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")

    # Shared title baseline across panels
    fig.text(
        0.282,
        0.922,
        "Pairwise ANI gap in NCBI prokaryotes " + _cite(50),
        fontsize=7.8,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )
    fig.text(
        0.754,
        0.922,
        "Homologous recombination and gene-flow barriers",
        fontsize=7.8,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )

    # ------------------------------------------------------------------
    # Panel (a): Pairwise ANI discontinuity across 8 billion NCBI pairs
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.088, 0.165, 0.392, 0.710))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.spines["left"].set_color(BLACK)
    ax_a.spines["bottom"].set_color(BLACK)
    ax_a.tick_params(direction="out", length=3.0, width=0.5, colors=BLACK)

    x = np.linspace(73.5, 100.0, 600)
    # Stylized bimodal density matching <83% inter-species vs >95% intra-species gap
    y_inter = 0.86 * np.exp(-0.5 * ((x - 78.0) / 1.55) ** 2)
    y_inter = np.where(x <= 83.0, y_inter, y_inter * np.exp(-((x - 83.0) / 0.65) ** 2))

    y_intra = 0.92 * np.exp(-0.5 * ((x - 97.7) / 0.78) ** 2)
    y_intra = np.where(x >= 95.0, y_intra, y_intra * np.exp(-((95.0 - x) / 0.55) ** 2))

    y_gap = 0.015 * np.exp(-0.5 * ((x - 89.0) / 4.2) ** 2)
    y_total = np.clip(y_inter + y_intra + y_gap, 0.0, 1.0)

    # Shaded discontinuity zone (83-95% ANI), capped cleanly below peak labels
    ax_a.axvspan(83.0, 95.0, ymin=0.0, ymax=0.77, facecolor=RED_BG, edgecolor="none", alpha=0.65, zorder=1)
    ax_a.axvline(83.0, ymin=0.0, ymax=0.77, color=BLUE, linestyle="--", linewidth=0.9, zorder=3)
    ax_a.axvline(95.0, ymin=0.0, ymax=0.77, color=GREEN_TXT, linestyle="--", linewidth=0.9, zorder=3)

    mask_inter = x <= 83.0
    mask_intra = x >= 95.0
    mask_mid = (x >= 83.0) & (x <= 95.0)
    ax_a.fill_between(x[mask_inter], 0.0, y_total[mask_inter], facecolor=BLUE_BG, alpha=0.95, zorder=2)
    ax_a.fill_between(x[mask_intra], 0.0, y_total[mask_intra], facecolor=GREEN_BG, alpha=0.95, zorder=2)
    ax_a.plot(x[mask_inter], y_total[mask_inter], color=BLUE, linewidth=1.4, zorder=4)
    ax_a.plot(x[mask_intra], y_total[mask_intra], color=GREEN, linewidth=1.4, zorder=4)
    ax_a.plot(x[mask_mid], y_total[mask_mid], color=RED_TXT, linewidth=1.0, zorder=4)

    ax_a.set_xlim(73.5, 101.6)
    ax_a.set_ylim(0.0, 1.24)
    ax_a.set_xticks((75, 80, 83, 90, 95, 100))
    ax_a.set_yticks((0.0, 0.5, 1.0))
    ax_a.set_yticklabels(("0", "0.5", "1.0"))
    ax_a.set_xlabel("Pairwise average nucleotide identity, ANI (%)", labelpad=4.0, color=BLACK)
    ax_a.set_ylabel("Relative pair density (schematic)", labelpad=4.0, color=BLACK)

    ax_a.text(
        78.1,
        1.08,
        "Inter-species\n<83% ANI",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_a.text(
        97.8,
        1.08,
        "Intra-species\n>95% ANI",
        fontsize=6.4,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_a.text(
        89.0,
        0.79,
        "ANI discontinuity\n(83-95% gap)",
        fontsize=6.5,
        fontweight="bold",
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_a.annotate(
        "",
        xy=(83.35, 0.64),
        xytext=(94.65, 0.64),
        arrowprops=dict(arrowstyle="<->", color=RED_TXT, lw=0.85, shrinkA=0, shrinkB=0),
        zorder=5,
    )
    ax_a.text(
        89.0,
        0.38,
        "8 billion pairs\n99.8% outside gap\nPersists without\nmost-sequenced spp.",
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.32", facecolor="white", edgecolor=GREY_BAND, linewidth=0.6),
        zorder=6,
    )

    # ------------------------------------------------------------------
    # Panel (b): Recombination discontinuities & S. islandicus gene flow
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.520, 0.055, 0.464, 0.830))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    # --- Top card: Named bacterial species recombination survey (ref 14) ---
    top_card = mpatches.FancyBboxPatch(
        (0.18, 5.45),
        9.64,
        4.22,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(top_card)

    ax_b.text(
        5.0,
        9.18,
        "Named bacterial species: recombinant polymorphisms " + _cite(14),
        fontsize=6.6,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    bar_x = 0.46
    bar_y = 7.36
    bar_h = 1.12
    bar_w = 9.08
    w_cont = bar_w * 0.55
    w_split = bar_w * 0.27
    w_rem = bar_w - w_cont - w_split

    seg_cont = mpatches.Rectangle(
        (bar_x, bar_y), w_cont, bar_h, facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.95, zorder=3
    )
    seg_split = mpatches.Rectangle(
        (bar_x + w_cont, bar_y),
        w_split,
        bar_h,
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=0.95,
        zorder=3,
    )
    seg_rem = mpatches.Rectangle(
        (bar_x + w_cont + w_split, bar_y),
        w_rem,
        bar_h,
        facecolor="white",
        edgecolor=GREY_BAND,
        linewidth=0.8,
        zorder=3,
    )
    ax_b.add_patch(seg_cont)
    ax_b.add_patch(seg_split)
    ax_b.add_patch(seg_rem)

    ax_b.text(
        bar_x + 0.5 * w_cont,
        bar_y + 0.5 * bar_h,
        "Over half (>50%)\nContinuous exchange",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        bar_x + w_cont + 0.5 * w_split,
        bar_y + 0.5 * bar_h,
        "Nearly 1/4\nMulti-species",
        fontsize=6.1,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        bar_x + w_cont + w_split + 0.5 * w_rem,
        bar_y + 0.5 * bar_h,
        "Other",
        fontsize=6.1,
        color=GREY_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    ax_b.text(
        5.0,
        6.28,
        "Sharp gene-flow discontinuities split multi-species complexes,\n"
        "but barriers do not simply track genome identity " + _cite(14),
        fontsize=6.1,
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # --- Bottom card: 12 Sulfolobus islandicus genomes (1 hot spring, ref 21) ---
    bot_card = mpatches.FancyBboxPatch(
        (0.18, 0.28),
        9.64,
        4.68,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b.add_patch(bot_card)

    ax_b.text(
        5.0,
        4.52,
        r"12 $\it{Sulfolobus\ islandicus}$ genomes (Kamchatka hot spring) " + _cite(21),
        fontsize=6.4,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    grp_left = mpatches.FancyBboxPatch(
        (0.56, 1.38),
        3.22,
        2.54,
        boxstyle="round,pad=0.10,rounding_size=0.32",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=1.0,
        zorder=2,
    )
    grp_right = mpatches.FancyBboxPatch(
        (6.22, 1.38),
        3.22,
        2.54,
        boxstyle="round,pad=0.10,rounding_size=0.32",
        facecolor=PURPLE_BG,
        edgecolor=PURPLE,
        linewidth=1.0,
        zorder=2,
    )
    ax_b.add_patch(grp_left)
    ax_b.add_patch(grp_right)

    ax_b.text(
        2.17,
        3.52,
        "Coexisting group 1",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        7.83,
        3.52,
        "Coexisting group 2",
        fontsize=6.4,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=5,
    )

    # Stylized internal exchange arrows arching cleanly above text
    ax_b.annotate(
        "",
        xy=(1.22, 2.74),
        xytext=(3.12, 2.74),
        arrowprops=dict(arrowstyle="<->", connectionstyle="arc3,rad=0.25", color=BLUE, lw=1.4),
        zorder=4,
    )
    ax_b.annotate(
        "",
        xy=(6.88, 2.74),
        xytext=(8.78, 2.74),
        arrowprops=dict(arrowstyle="<->", connectionstyle="arc3,rad=0.25", color=PURPLE, lw=1.4),
        zorder=4,
    )
    ax_b.text(
        2.17,
        1.94,
        "Higher within-group\ngene flow",
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    ax_b.text(
        7.83,
        1.94,
        "Higher within-group\ngene flow",
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    # Dashed barrier and weaker between-group arrow
    ax_b.plot((5.0, 5.0), (1.30, 4.00), color=RED_TXT, linestyle=":", linewidth=1.1, zorder=3)
    ax_b.annotate(
        "",
        xy=(6.10, 2.52),
        xytext=(3.90, 2.52),
        arrowprops=dict(arrowstyle="<->", color=ORANGE_TXT, lw=0.95, linestyle="--"),
        zorder=4,
    )
    ax_b.text(
        5.0,
        3.35,
        "Lower\nflow",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor=GREY_BG, edgecolor="none"),
        zorder=5,
    )
    ax_b.text(
        5.0,
        0.74,
        "Between-group gene flow declined over time " + _cite(21),
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig53_1_ani_recombination_discontinuities")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 53.1 (ANI gaps and recombination discontinuities)."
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