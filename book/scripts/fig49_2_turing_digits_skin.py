# FILE: fig49_2_turing_digits_skin.py
"""Figure 49.2: Experimental tests of Turing-like periodic patterns in skin,
palate and appendages.

Illustrative schematic drawn from Chapter 49 concepts and cited literature
(Refs. 40, 42, 43, 64, 67, 69); not raw empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

# House palette (STYLE_SPEC_batch8_v2)
BLUE = "#1F72AE"
BLUE_DARK = "#155A8A"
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
DARK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#ECEBF5"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)

    def _lin(ch):
        return ch / 12.92 if ch <= 0.03928 else ((ch + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated layout, typography, WCAG contrast, bounds, and frame gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.get_size_inches()
    dpi = fig.dpi
    max_x = fig_w * dpi
    max_y = fig_h * dpi
    margin_px = 2.0

    errors = []
    all_texts = fig.findobj(matplotlib.text.Text)
    visible_boxes = []

    for txt in all_texts:
        raw = txt.get_text()
        if not raw or not raw.strip() or not txt.get_visible():
            continue
        alpha = txt.get_alpha()
        if alpha is not None and alpha == 0:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt: {raw!r}")

        # 2. WCAG contrast >= 4.5:1 against white (or opaque bbox facecolor)
        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r, g, b, a = mcolors.to_rgba(fc)
            if a >= 0.9:
                bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(
                f"WCAG contrast {cr:.2f} < 4.5 for {raw!r} (fg={fg}, bg={bg})"
            )

        # 3. Text bounding box inside figure with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        if tb.width <= 0 or tb.height <= 0:
            continue
        if (
            tb.x0 < margin_px
            or tb.y0 < margin_px
            or tb.x1 > max_x - margin_px
            or tb.y1 > max_y - margin_px
        ):
            errors.append(
                f"Text out of figure bounds ({tb.x0:.1f},{tb.y0:.1f},"
                f"{tb.x1:.1f},{tb.y1:.1f} vs {max_x:.1f}x{max_y:.1f}): {raw!r}"
            )
        visible_boxes.append((raw, tb))

    # 4. Pairwise text-overlap check (zero text collisions)
    n_boxes = len(visible_boxes)
    for i in range(n_boxes):
        raw_i, bi = visible_boxes[i]
        for j in range(i + 1, n_boxes):
            raw_j, bj = visible_boxes[j]
            ox = min(bi.x1, bj.x1) - max(bi.x0, bj.x0)
            oy = min(bi.y1, bj.y1) - max(bi.y0, bj.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(f"Text overlap between {raw_i!r} and {raw_j!r}")

    # 5. Annotations inside data axes must not cross the axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ax_bb = ax.get_window_extent(renderer=renderer)
        for txt in ax.texts:
            raw = txt.get_text()
            if not raw or not raw.strip() or not txt.get_visible():
                continue
            tb = txt.get_window_extent(renderer=renderer)
            if (
                tb.x0 < ax_bb.x0 - 0.5
                or tb.y0 < ax_bb.y0 - 0.5
                or tb.x1 > ax_bb.x1 + 0.5
                or tb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Annotation crosses data axes frame: {raw!r}"
                )

    if errors:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_dot_patch(ax, x0, y0, w, h, pts, fc, ec, dot_color, dot_edge="none"):
    box = mpatches.FancyBboxPatch(
        (x0, y0), w, h,
        boxstyle="round,pad=0.008,rounding_size=0.02",
        facecolor=fc, edgecolor=ec, linewidth=0.8,
    )
    ax.add_patch(box)
    for px, py in pts:
        cx = x0 + px * w
        cy = y0 + py * h
        dot = mpatches.Circle(
            (cx, cy), 0.0155, facecolor=dot_color, edgecolor=dot_edge, linewidth=0.45,
        )
        ax.add_patch(dot)


def build_figure():
    plt.rcParams.update({
        "font.family": ["Liberation Sans", "DejaVu Sans"],
        "mathtext.fontset": "custom",
        "mathtext.rm": "Liberation Sans",
        "mathtext.it": "Liberation Sans:italic",
        "mathtext.bf": "Liberation Sans:bold",
        "font.size": 7.0,
        "axes.titlesize": 8.0,
        "axes.labelsize": 7.5,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="#FFFFFF")

    # Panel labels & titles
    fig.text(
        0.012, 0.930, "a", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.038, 0.932,
        "Mouse hair-follicle spacing & hierarchy",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.512, 0.930, "b", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.538, 0.932,
        "Palate, appendages and zebrafish skin",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )

    # ------------------------------------------------------------------
    # PANEL (a): Mouse hair follicles (WNT-DKK perturbations + hierarchy)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.014, 0.025, 0.476, 0.885))
    ax_a.axis("off")
    ax_a.set_xlim((-0.015, 1.015))
    ax_a.set_ylim((-0.015, 1.015))
    ax_a.set_aspect("equal")

    # Top container: WNT-DKK perturbations (Ref. 42)
    top_box = mpatches.FancyBboxPatch(
        (0.01, 0.505), 0.98, 0.478,
        boxstyle="round,pad=0.010,rounding_size=0.025",
        facecolor="#FAFAFA", edgecolor=GREY_BAND, linewidth=0.65,
    )
    ax_a.add_patch(top_box)
    ax_a.text(
        0.50, 0.942,
        "WNT–DKK reaction–diffusion perturbations " + _cite(42),
        fontsize=6.7, fontweight="bold", color=DARK, ha="center", va="center",
    )

    # 1. Wild-type regular spacing
    wt_pts = (
        (0.16, 0.22), (0.46, 0.22), (0.76, 0.22),
        (0.30, 0.50), (0.60, 0.50), (0.86, 0.50),
        (0.16, 0.78), (0.46, 0.78), (0.76, 0.78),
    )
    _draw_dot_patch(ax_a, 0.04, 0.642, 0.27, 0.242, wt_pts, BLUE_BG, BLUE, BLUE)
    ax_a.text(
        0.175, 0.562, "Wild type\nRegular spacing",
        fontsize=6.1, color=DARK, ha="center", va="center",
    )

    # 2. Transgenic DKK overexpression -> lower density
    dkk_pts = (
        (0.24, 0.25), (0.78, 0.28),
        (0.50, 0.55),
        (0.22, 0.80), (0.80, 0.78),
    )
    _draw_dot_patch(ax_a, 0.365, 0.642, 0.27, 0.242, dkk_pts, BLUE_BG, BLUE, BLUE_DARK)
    ax_a.text(
        0.500, 0.562, "DKK overexpression\nLower density",
        fontsize=6.1, color=BLUE_DARK, ha="center", va="center",
    )

    # 3. Moderate WNT suppression -> clustering
    wnt_pts = (
        (0.20, 0.24), (0.31, 0.29), (0.24, 0.39),
        (0.67, 0.26), (0.78, 0.23), (0.74, 0.37),
        (0.43, 0.71), (0.55, 0.75), (0.48, 0.85),
    )
    _draw_dot_patch(
        ax_a, 0.690, 0.642, 0.27, 0.242, wnt_pts, ORANGE_BG, ORANGE, ORANGE_TXT, ORANGE_BG,
    )
    ax_a.text(
        0.825, 0.562, "Mod. WNT suppression\nClustering",
        fontsize=6.1, color=ORANGE_TXT, ha="center", va="center",
    )

    # Bottom container: Hierarchical prepattern & latent mesenchymal mode (Ref. 67)
    bot_box = mpatches.FancyBboxPatch(
        (0.01, 0.015), 0.98, 0.452,
        boxstyle="round,pad=0.010,rounding_size=0.025",
        facecolor="#FAFAFA", edgecolor=GREY_BAND, linewidth=0.65,
    )
    ax_a.add_patch(bot_box)
    ax_a.text(
        0.50, 0.425,
        "Epidermal prepattern & latent mesenchymal mode " + _cite(67),
        fontsize=6.6, fontweight="bold", color=DARK, ha="center", va="center",
    )

    # Normal pathway: epidermal FGF-WNT-BMP -> dermal condensation
    epi_rect = mpatches.FancyBboxPatch(
        (0.032, 0.258), 0.440, 0.118,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.8,
    )
    ax_a.add_patch(epi_rect)
    ax_a.text(
        0.252, 0.328, "Epidermal FGF–WNT–BMP\nprepattern",
        fontsize=6.05, fontweight="bold", color=BLUE_DARK, ha="center", va="center",
        linespacing=1.18,
    )

    derm_rect = mpatches.FancyBboxPatch(
        (0.032, 0.050), 0.440, 0.122,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.8,
    )
    ax_a.add_patch(derm_rect)
    ax_a.text(
        0.252, 0.088, "Dermal condensation",
        fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
    )

    # Three periodic placode/condensate pairs with downward directing arrows
    for fx in (0.105, 0.252, 0.400):
        ax_a.add_patch(
            mpatches.Ellipse((fx, 0.264), 0.044, 0.016, facecolor=BLUE, edgecolor="none")
        )
        ax_a.annotate(
            "", xy=(fx, 0.175), xytext=(fx, 0.250),
            arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.85),
        )
        ax_a.add_patch(
            mpatches.Ellipse((fx, 0.144), 0.052, 0.030, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.6)
        )

    ax_a.text(
        0.326, 0.214, "Directs", fontsize=6.0, color=BLUE_DARK, ha="center", va="center",
    )

    # Wide channel for suppress prepattern transition arrow
    ax_a.annotate(
        "", xy=(0.648, 0.195), xytext=(0.495, 0.195),
        arrowprops=dict(arrowstyle="-|>", color=RED_TXT, lw=1.0, ls="--"),
    )
    ax_a.text(
        0.571, 0.268, "Suppress\nprepattern",
        fontsize=6.0, color=RED_TXT, ha="center", va="center",
    )

    # Latent mesenchymal self-organisation box
    lat_rect = mpatches.FancyBboxPatch(
        (0.662, 0.050), 0.305, 0.326,
        boxstyle="round,pad=0.008,rounding_size=0.02",
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.9,
    )
    ax_a.add_patch(lat_rect)
    ax_a.text(
        0.814, 0.314, "Latent mesenchymal\nself-organisation",
        fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
    )
    for gx in (0.725, 0.814, 0.903):
        ax_a.add_patch(
            mpatches.Circle((gx, 0.198), 0.023, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.6)
        )
    ax_a.text(
        0.814, 0.098, "TGFβ-driven\ncondensates",
        fontsize=6.0, color=DARK, ha="center", va="center",
    )

    # ------------------------------------------------------------------
    # PANEL (b): Three experimental comparison cards
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.025, 0.474, 0.885))
    ax_b.axis("off")
    ax_b.set_xlim((-0.015, 1.015))
    ax_b.set_ylim((-0.015, 1.015))

    # --- Card 1: Mammalian palatal rugae (Ref. 43) ---
    c1 = mpatches.FancyBboxPatch(
        (0.01, 0.688), 0.98, 0.295,
        boxstyle="round,pad=0.010,rounding_size=0.025",
        facecolor="#F7FAFD", edgecolor=BLUE, linewidth=0.75,
    )
    ax_b.add_patch(c1)

    in1 = mpatches.FancyBboxPatch(
        (0.030, 0.718), 0.275, 0.235,
        boxstyle="round,pad=0.005,rounding_size=0.015",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.6,
    )
    ax_b.add_patch(in1)
    pal_poly = mpatches.Polygon(
        ((0.075, 0.778), (0.095, 0.918), (0.168, 0.938),
         (0.240, 0.918), (0.260, 0.778)),
        closed=True, facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.6,
    )
    ax_b.add_patch(pal_poly)
    ax_b.plot((0.108, 0.228), (0.903, 0.903), color=BLUE, lw=1.7)
    ax_b.plot((0.098, 0.238), (0.865, 0.865), color=BLUE, lw=1.7)
    ax_b.plot((0.090, 0.165), (0.825, 0.825), color=ORANGE, lw=1.7)
    ax_b.plot((0.165, 0.244), (0.825, 0.841), color=ORANGE, lw=1.7)
    ax_b.plot((0.165, 0.244), (0.825, 0.807), color=ORANGE, lw=1.7)
    ax_b.plot((0.252, 0.272), (0.821, 0.831), color=RED_TXT, lw=1.0, ls="--")
    ax_b.text(
        0.168, 0.745, r"Bifurcating $\mathit{Shh}$",
        fontsize=6.0, color=BLUE_DARK, ha="center", va="center",
    )

    ax_b.text(
        0.335, 0.923,
        "Mammalian palatal rugae " + _cite(43),
        fontsize=6.8, fontweight="bold", color=BLUE_DARK, ha="left", va="center",
    )
    ax_b.text(
        0.335, 0.803,
        r"$\mathit{Shh}$ rugae form despite growth inhibition;" + "\n"
        + r"ruga excision induces bifurcating $\mathit{Shh}$ stripes;" + "\n"
        + "FGF and Shh act as activator–inhibitor pair",
        fontsize=6.05, color=DARK, ha="left", va="center", linespacing=1.32,
    )

    # --- Card 2: Mouse digits & catshark pectoral fins (Refs. 40, 64) ---
    c2 = mpatches.FancyBboxPatch(
        (0.01, 0.352), 0.98, 0.295,
        boxstyle="round,pad=0.010,rounding_size=0.025",
        facecolor="#F5FBF8", edgecolor=GREEN, linewidth=0.75,
    )
    ax_b.add_patch(c2)

    in2 = mpatches.FancyBboxPatch(
        (0.030, 0.382), 0.275, 0.235,
        boxstyle="round,pad=0.005,rounding_size=0.015",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.6,
    )
    ax_b.add_patch(in2)

    ang_m = np.linspace(0.28 * np.pi, 0.72 * np.pi, 5)
    mx0 = 0.102
    my0 = 0.445
    for ang in ang_m:
        ax_b.plot(
            (mx0 + 0.015 * np.cos(ang), mx0 + 0.068 * np.cos(ang)),
            (my0 + 0.025 * np.sin(ang), my0 + 0.130 * np.sin(ang)),
            color=GREEN, lw=1.7, solid_capstyle="round",
        )
    ax_b.text(0.102, 0.408, "Mouse", fontsize=6.0, color=GREEN_TXT, ha="center", va="center")

    ang_c = np.linspace(0.20 * np.pi, 0.80 * np.pi, 7)
    cx0 = 0.235
    cy0 = 0.445
    for ang in ang_c:
        ax_b.plot(
            (cx0 + 0.015 * np.cos(ang), cx0 + 0.062 * np.cos(ang)),
            (cy0 + 0.022 * np.sin(ang), cy0 + 0.125 * np.sin(ang)),
            color=BLUE, lw=1.35, solid_capstyle="round",
        )
    ax_b.text(0.235, 0.408, "Catshark", fontsize=6.0, color=BLUE_DARK, ha="center", va="center")

    ax_b.text(
        0.335, 0.587,
        "Mouse digits & catshark fins " + _cite(40, 64),
        fontsize=6.8, fontweight="bold", color=GREEN_TXT, ha="left", va="center",
    )
    ax_b.text(
        0.335, 0.467,
        "Conserved Bmp–Sox9–Wnt Turing network;\n"
        + "Bmp/Wnt perturbations match modulated model\n"
        + r"in mouse digits & $\mathit{Scyliorhinus\ canicula}$ fins",
        fontsize=6.05, color=DARK, ha="left", va="center", linespacing=1.32,
    )

    # --- Card 3: Zebrafish skin stripes (Ref. 69) ---
    c3 = mpatches.FancyBboxPatch(
        (0.01, 0.016), 0.98, 0.295,
        boxstyle="round,pad=0.010,rounding_size=0.025",
        facecolor="#FEF9F3", edgecolor=ORANGE, linewidth=0.75,
    )
    ax_b.add_patch(c3)

    in3 = mpatches.FancyBboxPatch(
        (0.030, 0.046), 0.275, 0.235,
        boxstyle="round,pad=0.005,rounding_size=0.015",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.6,
    )
    ax_b.add_patch(in3)

    stripe_ys = (0.238, 0.181, 0.124)
    for idx_s, sy in enumerate(stripe_ys):
        if idx_s == 1:
            ax_b.add_patch(mpatches.Rectangle((0.048, sy), 0.072, 0.028, facecolor=PURPLE, edgecolor="none"))
            ax_b.add_patch(mpatches.Rectangle((0.215, sy), 0.072, 0.028, facecolor=PURPLE, edgecolor="none"))
            ax_b.add_patch(
                mpatches.Rectangle(
                    (0.125, sy - 0.004), 0.085, 0.036,
                    facecolor=RED_BG, edgecolor=RED_TXT, lw=0.7, ls="--",
                )
            )
            ax_b.annotate(
                "", xy=(0.165, sy + 0.014), xytext=(0.118, sy + 0.014),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=0.95, mutation_scale=7.0),
            )
            ax_b.annotate(
                "", xy=(0.170, sy + 0.014), xytext=(0.217, sy + 0.014),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=0.95, mutation_scale=7.0),
            )
        else:
            ax_b.add_patch(mpatches.Rectangle((0.048, sy), 0.239, 0.028, facecolor=PURPLE, edgecolor="none"))
    ax_b.add_patch(mpatches.Rectangle((0.048, 0.211), 0.239, 0.024, facecolor=ORANGE_BG, edgecolor="none"))
    ax_b.add_patch(mpatches.Rectangle((0.048, 0.154), 0.239, 0.024, facecolor=ORANGE_BG, edgecolor="none"))

    ax_b.text(
        0.168, 0.076, "Ablation → regen.",
        fontsize=6.0, color=ORANGE_TXT, ha="center", va="center",
    )

    ax_b.text(
        0.335, 0.251,
        "Zebrafish skin stripes " + _cite(69),
        fontsize=6.8, fontweight="bold", color=ORANGE_TXT, ha="left", va="center",
    )
    ax_b.text(
        0.335, 0.131,
        "Laser ablation regenerates stripes via\n"
        + "pigment-cell interactions that generate\n"
        + "periodic Turing-like skin patterns",
        fontsize=6.05, color=DARK, ha="left", va="center", linespacing=1.32,
    )

    return fig


def main():
    idx = 1
    outdir = sys.argv[idx] if len(sys.argv) > idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig49_2_turing_digits_skin")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()