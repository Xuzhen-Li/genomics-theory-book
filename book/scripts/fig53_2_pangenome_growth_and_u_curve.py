# FILE: fig53_2_pangenome_growth_and_u_curve.py
"""Chapter 53, Figure 53.2: Pangenome growth curves and gene frequency distributions.

Illustrative theoretical curves and summary schematics drawn from Chapter 53
concepts and cited literature (refs 32, 35, 36, 110); curves and bar heights
illustrate model scaling and asymmetrical U-shaped distributions rather than
raw empirical counts.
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

    # Panel letters and shared title baseline
    fig.text(0.012, 0.932, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.506, 0.932, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.284,
        0.922,
        "Infinitely many genes growth models " + _cite(35, 36),
        fontsize=7.8,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )
    fig.text(
        0.754,
        0.922,
        "U-shaped gene frequency and graph classes " + _cite(32, 110),
        fontsize=7.8,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
    )

    # ------------------------------------------------------------------
    # Panel (a): Linear star-tree vs logarithmic coalescent-tree growth
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.088, 0.165, 0.392, 0.710))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.spines["left"].set_color(BLACK)
    ax_a.spines["bottom"].set_color(BLACK)
    ax_a.tick_params(direction="out", length=3.0, width=0.5, colors=BLACK)

    n_vals = np.linspace(1.0, 172.0, 340)
    core_level = 0.16
    init_slope = 0.012
    coal_scale = 16.0
    # Matched initial slope at n=1; coalescent stays strictly below linear star tree
    y_star = core_level + init_slope * (n_vals - 1.0)
    star_mask = y_star <= 1.09
    y_coal = core_level + init_slope * coal_scale * np.log(1.0 + (n_vals - 1.0) / coal_scale)
    y_coal_end = core_level + init_slope * coal_scale * np.log(1.0 + 171.0 / coal_scale)

    ax_a.plot(
        n_vals[star_mask],
        y_star[star_mask],
        color=ORANGE,
        linestyle="--",
        linewidth=1.55,
        zorder=4,
    )
    ax_a.plot(
        n_vals,
        y_coal,
        color=BLUE,
        linestyle="-",
        linewidth=1.7,
        zorder=5,
    )
    ax_a.scatter((172.0,), (y_coal_end,), color=BLUE, s=16.0, zorder=6)
    ax_a.axhline(core_level, color=GREEN, linestyle=":", linewidth=1.15, zorder=3)

    ax_a.set_xlim(0.0, 184.0)
    ax_a.set_ylim(0.0, 1.18)
    ax_a.set_xticks((1, 40, 80, 120, 172))
    ax_a.set_yticks((0.0, 0.5, 1.0))
    ax_a.set_yticklabels(("0", "0.5", "1.0"))
    ax_a.set_xlabel("Sampled genomes (n)", labelpad=4.0, color=BLACK)
    ax_a.set_ylabel("Relative pangenome size (schematic)", labelpad=4.0, color=BLACK)

    ax_a.text(
        8.0,
        1.03,
        "Star tree:\nlinear growth (~n)",
        fontsize=6.3,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=6,
    )
    ax_a.annotate(
        "",
        xy=(52.0, 0.78),
        xytext=(38.0, 0.94),
        arrowprops=dict(arrowstyle="->", color=ORANGE_TXT, lw=0.8),
        zorder=5,
    )

    ax_a.text(
        179.0,
        0.92,
        r"Coalescent tree (log growth)"
        + "\n"
        + r"Better fit: 172 $\it{Bacilli}$ "
        + _cite(35)
        + "\n(essential, slow, fast)",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
        ha="right",
        va="center",
        zorder=6,
    )
    ax_a.annotate(
        "",
        xy=(142.0, 0.61),
        xytext=(146.0, 0.77),
        arrowprops=dict(arrowstyle="->", color=BLUE_TXT, lw=0.8),
        zorder=5,
    )

    ax_a.text(
        8.0,
        0.08,
        "Core genome baseline",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=6,
    )

    ax_a.text(
        118.0,
        0.33,
        r"Open benchmark: 17 $\it{Escherichia\ coli}$ "
        + _cite(36)
        + "\n~2,200 core; >13,000 pangenome genes",
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.65),
        zorder=6,
    )

    # ------------------------------------------------------------------
    # Panel (b) top: Asymmetrical U-shaped gene frequency distribution
    # ------------------------------------------------------------------
    ax_b_top = fig.add_axes((0.578, 0.435, 0.402, 0.440))
    ax_b_top.spines["top"].set_visible(False)
    ax_b_top.spines["right"].set_visible(False)
    ax_b_top.spines["left"].set_color(BLACK)
    ax_b_top.spines["bottom"].set_color(BLACK)
    ax_b_top.tick_params(direction="out", length=2.8, width=0.5, colors=BLACK)

    k_vals = np.arange(1, 11)
    # Stylized asymmetrical U-shaped heights for 10-genome groups (ref 32)
    u_heights = np.array((0.86, 0.28, 0.13, 0.08, 0.06, 0.06, 0.07, 0.11, 0.24, 0.72))
    bar_colors = (
        ORANGE,
        ORANGE,
        BLUE,
        BLUE,
        BLUE,
        BLUE,
        BLUE,
        BLUE,
        GREEN,
        GREEN,
    )
    bar_edges = (
        ORANGE_TXT,
        ORANGE_TXT,
        BLUE_TXT,
        BLUE_TXT,
        BLUE_TXT,
        BLUE_TXT,
        BLUE_TXT,
        BLUE_TXT,
        GREEN_TXT,
        GREEN_TXT,
    )

    ax_b_top.bar(
        k_vals,
        u_heights,
        width=0.72,
        color=bar_colors,
        edgecolor=bar_edges,
        linewidth=0.6,
        alpha=0.86,
        zorder=3,
    )

    ax_b_top.set_xlim(0.3, 10.7)
    ax_b_top.set_ylim(0.0, 1.18)
    ax_b_top.set_xticks(tuple(int(v) for v in k_vals))
    ax_b_top.set_yticks((0.0, 0.5, 1.0))
    ax_b_top.set_yticklabels(("0", "0.5", "1.0"))
    ax_b_top.set_xlabel("Genomes carrying gene (k of 10)", labelpad=3.0, color=BLACK, fontsize=7.4)
    ax_b_top.set_ylabel("Relative gene count", labelpad=3.5, color=BLACK, fontsize=7.4)

    ax_b_top.text(
        1.55,
        1.03,
        "Cloud\n(rare)",
        fontsize=6.2,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_b_top.text(
        5.5,
        0.24,
        "Shell (moderate)",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_b_top.text(
        9.40,
        0.95,
        "Core\n(universal)",
        fontsize=6.2,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=6,
    )
    ax_b_top.text(
        5.5,
        0.65,
        "Nearly 400 groups of 10 spp. " + _cite(32) + "\nPurifying selection > neutrality",
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.28", facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.6),
        zorder=6,
    )

    # ------------------------------------------------------------------
    # Panel (b) bottom: PPanGGOLiN persistent-shell-cloud graph strip
    # ------------------------------------------------------------------
    ax_b_bot = fig.add_axes((0.520, 0.045, 0.464, 0.255))
    ax_b_bot.set_xlim(0.0, 10.0)
    ax_b_bot.set_ylim(0.0, 10.0)
    ax_b_bot.axis("off")

    bot_box = mpatches.FancyBboxPatch(
        (0.18, 0.45),
        9.64,
        8.95,
        boxstyle="round,pad=0.14,rounding_size=0.30",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.6,
        zorder=1,
    )
    ax_b_bot.add_patch(bot_box)

    ax_b_bot.text(
        5.0,
        8.20,
        "PPanGGOLiN graph partitioning " + _cite(110) + ": 439 isolate & 78 MAG spp.",
        fontsize=6.2,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    pill_specs = (
        (0.65, 2.35, ORANGE_BG, ORANGE, ORANGE_TXT, "Cloud"),
        (3.82, 2.36, BLUE_BG, BLUE, BLUE_TXT, "Shell"),
        (7.00, 2.35, GREEN_BG, GREEN, GREEN_TXT, "Persistent"),
    )
    for px, pw, fc, ec, tc, txt_lbl in pill_specs:
        pill = mpatches.FancyBboxPatch(
            (px, 3.65),
            pw,
            2.65,
            boxstyle="round,pad=0.10,rounding_size=0.35",
            facecolor=fc,
            edgecolor=ec,
            linewidth=0.95,
            zorder=3,
        )
        ax_b_bot.add_patch(pill)
        ax_b_bot.text(
            px + 0.5 * pw,
            4.98,
            txt_lbl,
            fontsize=6.4,
            fontweight="bold",
            color=tc,
            ha="center",
            va="center",
            zorder=5,
        )

    ax_b_bot.annotate(
        "",
        xy=(3.72, 4.98),
        xytext=(3.10, 4.98),
        arrowprops=dict(arrowstyle="<->", color=GREY_TXT, lw=0.9),
        zorder=4,
    )
    ax_b_bot.annotate(
        "",
        xy=(6.90, 4.98),
        xytext=(6.28, 4.98),
        arrowprops=dict(arrowstyle="<->", color=GREY_TXT, lw=0.9),
        zorder=4,
    )

    ax_b_bot.text(
        5.0,
        1.78,
        "Genomic-neighbourhood graphs: shell share independent of genome size",
        fontsize=6.05,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig53_2_pangenome_growth_and_u_curve")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 53.2 (pangenome growth curves and U-shaped gene frequency)."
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