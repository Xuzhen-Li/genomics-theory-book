# FILE: fig51_1_prebiotic_synthesis_routes.py
"""Figure 51.1: Prebiotic routes to nucleotides, amino acids and metabolic precursors.

Schematic drawn for this book from Chapter 51 concepts and cited literature
(Refs. 23, 24, 25, 26, 27, 30, 32, 59, 93, 95); Panel (b) lower bar chart
summarises reported upper-bound yields from hydrothermal mineral CO2 fixation
(Ref. 93) alongside the near-millimolar native-metal benchmark (Ref. 95).
"""

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np


MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_DARK = "#145382"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
DARK_GREY = "#333333"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#F1F0F7"
RED_BG = "#F6DEDE"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r_ch, g_ch, b_ch = to_rgb(color)
    out = []
    for ch in (r_ch, g_ch, b_ch):
        if ch <= 0.03928:
            out.append(ch / 12.92)
        else:
            out.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = out
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_contrast(fg_color, bg_color):
    l1 = _rel_luminance(fg_color)
    l2 = _rel_luminance(bg_color)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _collect_visible_texts(fig, renderer):
    entries = []
    seen = set()

    def _add(txt, ax_obj, is_interior):
        if id(txt) in seen:
            return
        if not txt.get_visible():
            return
        label = txt.get_text()
        if not label or not label.strip():
            return
        bb = txt.get_window_extent(renderer=renderer)
        if bb.width <= 0.0 or bb.height <= 0.0:
            return
        seen.add(id(txt))
        entries.append((txt, bb, ax_obj, is_interior))

    for txt in fig.texts:
        _add(txt, None, False)

    for ax in fig.axes:
        for txt in ax.texts:
            _add(txt, ax, True)
        for title_obj in (ax.title, ax._left_title, ax._right_title):
            _add(title_obj, ax, False)
        if ax.axison:
            _add(ax.xaxis.label, ax, False)
            _add(ax.yaxis.label, ax, False)
            x_lo, x_hi = ax.get_xlim()
            x_min, x_max = min(x_lo, x_hi), max(x_lo, x_hi)
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                if x_min - 1e-9 <= loc <= x_max + 1e-9:
                    _add(tick.label1, ax, False)
            y_lo, y_hi = ax.get_ylim()
            y_min, y_max = min(y_lo, y_hi), max(y_lo, y_hi)
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                if y_min - 1e-9 <= loc <= y_max + 1e-9:
                    _add(tick.label1, ax, False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add(txt, ax, False)
    return entries


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bb = fig.get_window_extent(renderer=renderer)
    fig_w = fig_bb.width
    fig_h = fig_bb.height

    entries = _collect_visible_texts(fig, renderer)
    errors = []

    for txt, bb, ax_obj, is_interior in entries:
        label_repr = repr(txt.get_text().replace("\n", " "))
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt for {label_repr}")

        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r_bg, g_bg, b_bg, a_bg = fc
            if a_bg > 0.5:
                bg = (r_bg, g_bg, b_bg)
        ratio = _wcag_contrast(txt.get_color(), bg)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {label_repr}")

        if bb.x0 < 2.0 or bb.y0 < 2.0 or bb.x1 > fig_w - 2.0 or bb.y1 > fig_h - 2.0:
            errors.append(
                f"Out of figure bounds (>=2 px margin) for {label_repr}: "
                f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs ({fig_w:.1f}, {fig_h:.1f})"
            )

        if is_interior and ax_obj is not None and ax_obj.axison:
            ax_bb = ax_obj.get_window_extent(renderer=renderer)
            if (
                bb.x0 < ax_bb.x0 - 0.5
                or bb.y0 < ax_bb.y0 - 0.5
                or bb.x1 > ax_bb.x1 + 0.5
                or bb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Interior annotation crosses axes frame for {label_repr}: "
                    f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs "
                    f"({ax_bb.x0:.1f}, {ax_bb.y0:.1f}, {ax_bb.x1:.1f}, {ax_bb.y1:.1f})"
                )

    for idx_a, (txt_a, bb_a, _, _) in enumerate(entries):
        for idx_b, (txt_b, bb_b, _, _) in enumerate(entries):
            if idx_b <= idx_a:
                continue
            ov_x = min(bb_a.x1, bb_b.x1) - max(bb_a.x0, bb_b.x0)
            ov_y = min(bb_a.y1, bb_b.y1) - max(bb_a.y0, bb_b.y0)
            if ov_x > 0.5 and ov_y > 0.5:
                la = repr(txt_a.get_text().replace("\n", " "))
                lb = repr(txt_b.get_text().replace("\n", " "))
                errors.append(
                    f"Text overlap ({ov_x:.1f}x{ov_y:.1f} px) between {la} and {lb}"
                )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300, facecolor="white")
    fig.savefig(path_noext + ".svg", facecolor="white")
    plt.close(fig)


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.7, radius=1.5, ls="-", zorder=2):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.25,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, x0, y0, x1, y1, color, lw=1.0, zorder=4):
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>,head_length=2.8,head_width=1.8",
        color=color,
        linewidth=lw,
        shrinkA=0.0,
        shrinkB=0.0,
        zorder=zorder,
    )
    ax.add_patch(arr)


def build_figure(out_dir):
    plt.rcParams.update(
        {
            "font.family": ["Liberation Sans", "DejaVu Sans"],
            "mathtext.default": "regular",
            "mathtext.fontset": "dejavusans",
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 88 * MM), facecolor="white")

    # Panel letters & titles
    fig.text(0.012, 0.936, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.040,
        0.939,
        "Prebiotic nucleotide and precursor synthesis routes",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )
    fig.text(0.525, 0.936, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.553,
        0.939,
        "Spark, meteoritic and hydrothermal-mineral sources",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )

    # =========================================================================
    # Panel (a): Three-track schematic of prebiotic nucleotide/precursor routes
    # =========================================================================
    ax_a = fig.add_axes((0.014, 0.030, 0.498, 0.896))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    # Consistent horizontal box geometry across tracks
    x_l, w_l = 2.2, 30.8
    x_m, w_m = 38.2, 27.6
    x_r, w_r = 71.0, 26.8

    # Column headers aligned to box centres
    ax_a.text(x_l + w_l * 0.5, 97.6, "Feedstocks", fontsize=6.0, fontweight="bold", color=GREY_TXT, ha="center", va="center")
    ax_a.text(x_m + w_m * 0.5, 97.6, "Reaction route", fontsize=6.0, fontweight="bold", color=GREY_TXT, ha="center", va="center")
    ax_a.text(x_r + w_r * 0.5, 97.6, "Reported products", fontsize=6.0, fontweight="bold", color=GREY_TXT, ha="center", va="center")

    # --- Track 1: Cyanosulfidic UV photoredox (Ref. 25) ---
    _draw_box(ax_a, 0.8, 70.5, 98.4, 24.0, BLUE_BG, BLUE, lw=0.7, radius=1.8, zorder=1)
    ax_a.text(
        2.5,
        91.5,
        f"Cyanosulfidic UV photoredox {_cite(25)}",
        fontsize=6.5,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        zorder=3,
    )
    _draw_box(ax_a, x_l, 72.8, w_l, 15.6, "#FFFFFF", BLUE, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_l + w_l * 0.5,
        80.6,
        "HCN (+ derivatives)\n+ H$_2$S + UV light\nCu(I)–Cu(II) cycling",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )
    _draw_arrow(ax_a, x_l + w_l + 0.7, 80.6, x_m - 0.7, 80.6, BLUE_DARK, lw=1.0)
    _draw_box(ax_a, x_m, 72.8, w_m, 15.6, "#FFFFFF", BLUE, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_m + w_m * 0.5,
        80.6,
        "UV-driven\nreductive\nhomologation",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )
    _draw_arrow(ax_a, x_m + w_m + 0.7, 80.6, x_r - 0.7, 80.6, BLUE_DARK, lw=1.0)
    _draw_box(ax_a, x_r, 72.8, w_r, 15.6, "#FFFFFF", BLUE_DARK, lw=0.85, radius=1.2, zorder=2)
    ax_a.text(
        x_r + w_r * 0.5,
        80.6,
        "Ribonucleotide,\namino acid &\nlipid precursors",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )

    # --- Track 2: Activated pyrimidine ribonucleotides (Ref. 23) ---
    _draw_box(ax_a, 0.8, 34.5, 98.4, 33.4, GREEN_BG, GREEN, lw=0.7, radius=1.8, zorder=1)
    ax_a.text(
        2.5,
        64.8,
        f"Activated pyrimidine ribonucleotides (bypassing free ribose) {_cite(23)}",
        fontsize=6.4,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    _draw_box(ax_a, x_l, 42.5, w_l, 19.2, "#FFFFFF", GREEN, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_l + w_l * 0.5,
        52.1,
        "Cyanamide,\ncyanoacetylene,\nglycolaldehyde,\nglyceraldehyde + P$_{\\mathrm{i}}$",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.08,
        zorder=3,
    )
    _draw_arrow(ax_a, x_l + w_l + 0.7, 52.1, x_m - 0.7, 52.1, GREEN_TXT, lw=1.0)
    _draw_box(ax_a, x_m, 42.5, w_m, 19.2, "#FFFFFF", GREEN, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_m + w_m * 0.5,
        52.1,
        "Arabinose\namino-oxazoline\n↓\nAnhydronucleoside",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.08,
        zorder=3,
    )
    _draw_arrow(ax_a, x_m + w_m + 0.7, 52.1, x_r - 0.7, 52.1, GREEN_TXT, lw=1.0)
    _draw_box(ax_a, x_r, 42.5, w_r, 19.2, "#FFFFFF", GREEN_TXT, lw=0.85, radius=1.2, zorder=2)
    ax_a.text(
        x_r + w_r * 0.5,
        52.1,
        "Activated\npyrimidine\nribonucleotides",
        fontsize=6.0,
        fontweight="bold",
        color=GREEN_TXT,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )
    ax_a.text(
        50.0,
        38.1,
        "Late P$_{\\mathrm{i}}$: acid/base & nucleophilic catalyst + buffer (3 earlier steps)",
        fontsize=6.0,
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=3,
    )

    # --- Track 3: Wet-dry one-pot nucleotide synthesis (Ref. 59) ---
    _draw_box(ax_a, 0.8, 10.2, 98.4, 21.6, PURPLE_BG, PURPLE, lw=0.7, radius=1.8, zorder=1)
    ax_a.text(
        2.5,
        28.8,
        f"Wet–dry one-pot nucleotide synthesis {_cite(59)}",
        fontsize=6.5,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="center",
        zorder=3,
    )
    _draw_box(ax_a, x_l, 12.2, w_l, 13.6, "#FFFFFF", PURPLE, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_l + w_l * 0.5,
        19.0,
        "Hydroxylamine or\nhydroxylamine\ndisulfonate",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=3,
    )
    _draw_arrow(ax_a, x_l + w_l + 0.7, 19.0, x_m - 0.7, 19.0, PURPLE, lw=1.0)
    _draw_box(ax_a, x_m, 12.2, w_m, 13.6, "#FFFFFF", PURPLE, lw=0.6, radius=1.2, zorder=2)
    ax_a.text(
        x_m + w_m * 0.5,
        19.0,
        "Wet–dry cycles\n(essentially one pot)",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )
    _draw_arrow(ax_a, x_m + w_m + 0.7, 19.0, x_r - 0.7, 19.0, PURPLE, lw=1.0)
    _draw_box(ax_a, x_r, 12.2, w_r, 13.6, "#FFFFFF", PURPLE, lw=0.85, radius=1.2, zorder=2)
    ax_a.text(
        x_r + w_r * 0.5,
        19.0,
        "Purine & pyrimidine\nNMPs and NDPs",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        linespacing=1.18,
        zorder=3,
    )

    # --- Caveat footer ---
    _draw_box(ax_a, 0.8, 0.8, 98.4, 6.8, GREY_BG, GREY_BAND, lw=0.6, radius=1.2, ls="--", zorder=1)
    ax_a.text(
        50.0,
        4.2,
        f"Lab feasibility only: steps stay unlinked without human intervention {_cite(27)}",
        fontsize=6.0,
        color=DARK_GREY,
        ha="center",
        va="center",
        zorder=3,
    )

    # =========================================================================
    # Panel (b) top: Endogenous spark discharge vs exogenous meteoritic inputs
    # =========================================================================
    ax_b1 = fig.add_axes((0.528, 0.578, 0.458, 0.342))
    ax_b1.set_xlim(0.0, 100.0)
    ax_b1.set_ylim(0.0, 100.0)
    ax_b1.axis("off")

    # Card 1: Endogenous spark discharge (Refs. 30, 32)
    _draw_box(ax_b1, 0.8, 53.5, 98.4, 44.0, ORANGE_BG, ORANGE, lw=0.75, radius=2.0, zorder=1)
    ax_b1.text(
        3.5,
        88.0,
        "Endogenous spark-discharge synthesis",
        fontsize=6.7,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_b1.text(
        3.5,
        74.5,
        f"• H$_2$S-rich discharge (1958): 23 amino acids, 4 amines {_cite(30)}",
        fontsize=6.1,
        color=BLACK,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_b1.text(
        3.5,
        62.0,
        f"• Neutral atmosphere: amino acids boosted by Fe$^{{2+}}$ {_cite(32)}",
        fontsize=6.1,
        color=BLACK,
        ha="left",
        va="center",
        zorder=3,
    )

    # Card 2: Exogenous meteoritic delivery (Refs. 24, 26)
    _draw_box(ax_b1, 0.8, 2.5, 98.4, 44.0, PURPLE_BG, PURPLE, lw=0.75, radius=2.0, zorder=1)
    ax_b1.text(
        3.5,
        37.0,
        "Exogenous meteoritic delivery",
        fontsize=6.7,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_b1.text(
        3.5,
        23.5,
        f"• Primitive meteorites: extraterrestrial ribose & sugars {_cite(24)}",
        fontsize=6.1,
        color=BLACK,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_b1.text(
        3.5,
        11.0,
        f"• Carbonaceous (3 samples): G, A, C, U, T + isomers (ppt) {_cite(26)}",
        fontsize=6.1,
        color=BLACK,
        ha="left",
        va="center",
        zorder=3,
    )

    # =========================================================================
    # Panel (b) bottom: Hydrothermal mineral CO2 fixation & native-metal yields
    # =========================================================================
    ax_b2 = fig.add_axes((0.608, 0.115, 0.376, 0.388))
    ax_b2.set_title(
        f"Mineral CO$_2$ fixation (100 °C, H$_2$, +CH$_4$) {_cite(93)}",
        fontsize=6.8,
        fontweight="bold",
        color=BLACK,
        loc="left",
        pad=5.0,
    )

    products = ("Pyruvate", "Methanol", "Acetate", "Formate")
    yields_uM = np.array((10.0, 100.0, 100.0, 200000.0))
    y_pos = np.arange(len(products))
    bar_labels = ("≤10 μM", "≤100 μM", "≤100 μM", "≤200 mM")

    ax_b2.barh(
        y_pos,
        yields_uM,
        height=0.54,
        color=BLUE,
        edgecolor=BLUE_DARK,
        linewidth=0.5,
        zorder=3,
    )
    ax_b2.set_xscale("log")
    ax_b2.set_xlim(1.0, 2.2e6)
    ax_b2.set_ylim(-0.58, 3.55)
    ax_b2.set_yticks(y_pos)
    ax_b2.set_yticklabels(products, fontsize=6.5, color=BLACK)
    ax_b2.set_xticks((1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0, 1000000.0))
    ax_b2.set_xticklabels(
        ("1", "10", r"$10^2$", r"$10^3$", r"$10^4$", r"$10^5$", r"$10^6$"),
        fontsize=6.3,
        color=BLACK,
    )
    ax_b2.xaxis.set_minor_locator(plt.NullLocator())
    ax_b2.set_xlabel("Reported upper yield (μM, log scale)", fontsize=6.8, color=BLACK, labelpad=3.0)

    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)
    ax_b2.tick_params(axis="both", which="major", length=2.5, width=0.5, pad=2.0)

    for yi, val, blab in zip(y_pos, yields_uM, bar_labels):
        ax_b2.text(
            val * 1.10,
            yi,
            blab,
            fontsize=6.0,
            color=BLUE_DARK,
            fontweight="bold",
            ha="left",
            va="center",
            zorder=4,
        )

    # Native-metal CO2 reduction benchmark at ~1 mM = 1,000 uM (Ref. 95)
    ax_b2.axvline(1000.0, color=ORANGE_TXT, linestyle="--", linewidth=0.85, zorder=2)
    ax_b2.annotate(
        f"Native Fe$^0$/Ni$^0$/Co$^0$ {_cite(95)}\nnear-mM acetate & pyruvate\n(30–100 °C, 1–40 bar)",
        xy=(1120.0, 0.25),
        xytext=(3800.0, 0.35),
        fontsize=6.0,
        color=ORANGE_TXT,
        ha="left",
        va="center",
        linespacing=1.16,
        bbox=dict(
            boxstyle="round,pad=0.25",
            facecolor=ORANGE_BG,
            edgecolor=ORANGE,
            linewidth=0.55,
        ),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.35,head_width=0.22",
            color=ORANGE_TXT,
            lw=0.85,
            shrinkA=1.0,
            shrinkB=1.0,
        ),
        zorder=5,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig51_1_prebiotic_synthesis_routes")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 51.1.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()