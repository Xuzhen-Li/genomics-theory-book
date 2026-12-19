# FILE: fig51_2_protocell_rna_copying.py
"""Figure 51.2: Model protocell membranes and non-enzymatic RNA copying.

Schematic drawn for this book from Chapter 51 concepts and cited literature
(Refs. 35, 36, 38, 45, 63, 64, 65).
"""

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import (
    Arc,
    Circle,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
)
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
LUMEN_BG = "#EEF4FA"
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


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.7, radius=1.6, ls="-", zorder=2):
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


def _draw_arrow(ax, x0, y0, x1, y1, color, lw=1.0, rad=0.0, ls="-", zorder=5):
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>,head_length=2.8,head_width=1.8",
        connectionstyle=f"arc3,rad={rad}",
        color=color,
        linewidth=lw,
        linestyle=ls,
        shrinkA=0.0,
        shrinkB=0.0,
        zorder=zorder,
    )
    ax.add_patch(arr)


def _draw_wavy_rna(ax, x0, y0, length, amp=0.9, cycles=2.5, color=GREEN_TXT, lw=1.0, zorder=4):
    xs = np.linspace(x0, x0 + length, 40)
    ys = y0 + amp * np.sin(np.linspace(0.0, cycles * 2.0 * np.pi, 40))
    ax.plot(xs, ys, color=color, linewidth=lw, solid_capstyle="round", zorder=zorder)


def _draw_pearled_filament(ax, cx, cy, half_len, r_base, r_amp, n_lobes, fc, ec, lw, zorder):
    xs_top = np.linspace(-half_len, half_len, 140)
    t = xs_top / half_len
    cap = np.sqrt(np.clip(1.0 - t ** 6, 0.0, 1.0))
    mod = r_base + r_amp * np.cos(n_lobes * np.pi * t)
    ys_top = cy + cap * mod
    ys_bot = cy - cap * mod
    xs_poly = np.concatenate((cx + xs_top, cx + np.flip(xs_top)))
    ys_poly = np.concatenate((ys_top, np.flip(ys_bot)))
    pts = np.column_stack((xs_poly, ys_poly))
    poly = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(poly)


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
        "Protocell vesicle permeability and Mg$^{2+}$ chelation",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )
    fig.text(0.512, 0.936, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.540,
        0.939,
        "Non-enzymatic RNA copying and shear division",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )

    # =========================================================================
    # Panel (a): Fatty acid bilayer vesicle cross-section schematic
    # =========================================================================
    ax_a = fig.add_axes((0.014, 0.028, 0.486, 0.896))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.set_aspect("equal", adjustable="box")
    ax_a.axis("off")

    cx, cy = 29.6, 53.5
    r_out = 22.0
    r_in = 16.8
    r_mid = 0.5 * (r_out + r_in)

    # Bilayer hydrophobic background and interior lumen
    ax_a.add_patch(Circle((cx, cy), r_out, facecolor="#F7F9FC", edgecolor="none", zorder=1))
    ax_a.add_patch(Circle((cx, cy), r_in, facecolor=LUMEN_BG, edgecolor="none", zorder=1))

    # Draw single-chain amphiphile bilayer units around the ring
    n_lipids = 42
    angles_deg = np.linspace(0.0, 360.0, n_lipids, endpoint=False)
    for ang_deg in angles_deg:
        # Leave passive entry channel gap around 123-148 deg
        if 123.0 <= ang_deg <= 148.0:
            continue
        rad = np.deg2rad(ang_deg)
        ux, uy = np.cos(rad), np.sin(rad)

        # Highlight lower-right arc (292-348 deg) as C10-C15 + C10 isoprenoid domain
        is_iso = 292.0 <= ang_deg <= 348.0
        head_fc = ORANGE if is_iso else BLUE
        head_ec = ORANGE_TXT if is_iso else BLUE_DARK
        tail_c = "#C68642" if is_iso else "#7B9DBB"

        # Radial hydrophobic tails
        ax_a.plot(
            (cx + (r_out - 1.1) * ux, cx + (r_mid + 0.32) * ux),
            (cy + (r_out - 1.1) * uy, cy + (r_mid + 0.32) * uy),
            color=tail_c,
            linewidth=0.75,
            zorder=2,
        )
        ax_a.plot(
            (cx + (r_in + 1.1) * ux, cx + (r_mid - 0.32) * ux),
            (cy + (r_in + 1.1) * uy, cy + (r_mid - 0.32) * uy),
            color=tail_c,
            linewidth=0.75,
            zorder=2,
        )
        # Outer and inner hydrophilic headgroups
        ax_a.add_patch(
            Circle((cx + r_out * ux, cy + r_out * uy), 1.08, facecolor=head_fc, edgecolor=head_ec, linewidth=0.35, zorder=3)
        )
        ax_a.add_patch(
            Circle((cx + r_in * ux, cy + r_in * uy), 1.08, facecolor=head_fc, edgecolor=head_ec, linewidth=0.35, zorder=3)
        )

    # External activated nucleotides entering passively (Ref. 38)
    nt_coords = ((5.2, 80.0), (10.4, 83.6), (7.6, 74.6))
    for nx, ny in nt_coords:
        ax_a.add_patch(Circle((nx, ny), 1.45, facecolor=BLUE, edgecolor=BLUE_DARK, linewidth=0.5, zorder=4))
        ax_a.add_patch(Circle((nx + 1.45, ny + 0.85), 0.70, facecolor=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.35, zorder=4))

    _draw_arrow(ax_a, 11.6, 75.5, 20.6, 64.8, BLUE_DARK, lw=1.15, rad=-0.12, zorder=5)
    ax_a.text(
        1.8,
        93.0,
        f"Activated nucleotides\nPassive transmembrane entry {_cite(38)}",
        fontsize=6.1,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        linespacing=1.18,
        zorder=5,
    )

    # Inside lumen: RNA template & nascent strand copying (Ref. 38)
    ax_a.plot((18.5, 40.7), (59.6, 59.6), color=BLUE_DARK, linewidth=1.35, solid_capstyle="round", zorder=3)
    for bx in np.linspace(20.2, 39.0, 7):
        ax_a.plot((bx, bx), (59.6, 57.6), color=BLUE_DARK, linewidth=0.65, zorder=3)
    ax_a.plot((18.5, 31.2), (55.2, 55.2), color=GREEN_TXT, linewidth=1.35, solid_capstyle="round", zorder=3)
    for bx in np.linspace(20.2, 29.6, 4):
        ax_a.plot((bx, bx), (55.2, 57.1), color=GREEN_TXT, linewidth=0.65, zorder=3)
    ax_a.text(
        29.6,
        49.8,
        f"Retained RNA\ncopying {_cite(38)}",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    # Inside lower lumen: Citrate-chelated Mg2+ complex (Ref. 35)
    mg_x, mg_y = 28.8, 41.2
    ax_a.add_patch(Circle((mg_x, mg_y), 1.9, facecolor=GREEN, edgecolor=GREEN_TXT, linewidth=0.6, zorder=4))
    ax_a.add_patch(
        Arc((mg_x, mg_y), 6.2, 6.2, angle=0.0, theta1=120.0, theta2=310.0, color=GREEN_TXT, linewidth=1.35, zorder=4)
    )
    ax_a.text(
        mg_x + 3.0,
        mg_y,
        "Mg$^{2+}$",
        fontsize=6.0,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=5,
    )

    # Right Callout 1: Citrate-Mg2+ chelation (Ref. 35)
    _draw_box(ax_a, 57.0, 56.5, 42.0, 32.5, GREEN_BG, GREEN, lw=0.75, radius=1.8, zorder=2)
    ax_a.text(
        59.4,
        85.0,
        f"Citrate–Mg$^{{2+}}$ chelation {_cite(35)}",
        fontsize=6.2,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    citrate_bullets = (
        (78.2, "Preserves fatty acid\nvesicle membranes"),
        (70.0, "Enables Mg$^{2+}$-driven\nRNA copying"),
        (61.6, "Shields RNA from\nMg$^{2+}$ degradation"),
    )
    for by, btxt in citrate_bullets:
        ax_a.add_patch(Circle((60.0, by + 1.3), 0.52, facecolor=GREEN_TXT, edgecolor="none", zorder=3))
        ax_a.text(
            62.0,
            by,
            btxt,
            fontsize=6.0,
            color=BLACK,
            ha="left",
            va="center",
            linespacing=1.14,
            zorder=3,
        )
    _draw_arrow(ax_a, 56.6, 61.5, 40.5, 43.2, GREEN_TXT, lw=0.9, rad=0.14, ls="--", zorder=5)

    # Right Callout 2: C10-C15 + C10 isoprenoid vesicles (Ref. 36)
    _draw_box(ax_a, 57.0, 21.0, 42.0, 30.8, ORANGE_BG, ORANGE, lw=0.75, radius=1.8, zorder=2)
    ax_a.text(
        59.4,
        47.6,
        f"Saline-alkaline vesicles {_cite(36)}",
        fontsize=6.2,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_a.text(
        59.4,
        33.4,
        "C$_{10}$–C$_{15}$ amphiphiles\n+ C$_{10}$ isoprenoids:\npH ~6.5 to >12 with\nseawater ions\n(readily at ~70 °C)",
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.18,
        zorder=3,
    )
    _draw_arrow(ax_a, 56.6, 36.2, 49.5, 39.2, ORANGE_TXT, lw=0.95, rad=-0.08, zorder=5)

    # Bottom summary strip for bilayer composition (Ref. 38)
    _draw_box(ax_a, 1.2, 1.5, 97.6, 14.5, BLUE_BG, BLUE, lw=0.7, radius=1.6, zorder=2)
    ax_a.text(
        50.0,
        11.5,
        f"Fatty acid, alcohol & glycerol monoester bilayer {_cite(38)}",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        ha="center",
        va="center",
        zorder=3,
    )
    ax_a.text(
        50.0,
        5.5,
        "Retains oligonucleotides; admits monomers passively",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        zorder=3,
    )

    # =========================================================================
    # Panel (b): Non-enzymatic RNA copying & shear-induced vesicle division
    # =========================================================================
    ax_b = fig.add_axes((0.514, 0.028, 0.474, 0.896))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # --- Top card: Molecular RNA copying mechanisms (Refs. 63, 64, 65) ---
    _draw_box(ax_b, 0.8, 47.5, 98.4, 51.0, "#F9FBFC", BLUE, lw=0.7, radius=1.8, zorder=1)
    ax_b.text(
        3.0,
        95.2,
        "Template-directed primer extension & mixed-sequence copying",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        zorder=3,
    )

    # RNA template strand (3' -> 5')
    y_tmpl = 70.5
    ax_b.plot((11.0, 89.0), (y_tmpl, y_tmpl), color=BLUE_DARK, linewidth=1.6, solid_capstyle="round", zorder=3)
    ax_b.text(7.2, y_tmpl, "3′", fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4)
    ax_b.text(92.8, y_tmpl, "5′", fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4)
    ax_b.text(50.0, 65.8, "Mixed-sequence RNA template", fontsize=6.0, color=BLUE_DARK, ha="center", va="center", zorder=4)

    bx1, bx2, bx3, bx4, bx5, bx6, bx7, bx8 = tuple(float(v) for v in np.linspace(16.0, 84.0, 8))
    all_bxs = (bx1, bx2, bx3, bx4, bx5, bx6, bx7, bx8)
    for bx in all_bxs:
        ax_b.plot((bx, bx), (y_tmpl, y_tmpl + 3.2), color=BLUE_DARK, linewidth=0.8, zorder=3)

    # Extending primer strand (5' -> 3'-OH) paired to first 3 bases
    y_prim = 79.0
    ax_b.plot((11.0, 39.5), (y_prim, y_prim), color=GREEN_TXT, linewidth=1.6, solid_capstyle="round", zorder=3)
    ax_b.text(7.2, y_prim, "5′", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)
    ax_b.text(24.0, 83.2, "Primer (3′-OH)", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)
    for bx in (bx1, bx2, bx3):
        ax_b.plot((bx, bx), (y_prim, y_prim - 3.2), color=GREEN_TXT, linewidth=0.8, zorder=3)
        ax_b.plot((bx, bx), (y_tmpl + 3.6, y_prim - 3.6), color=GREY_BAND, linewidth=0.7, linestyle=":", zorder=2)

    # Imidazolium-bridged dinucleotide intermediate (Ref. 65) over bases 4 & 5
    bx_mid = 0.5 * (bx4 + bx5)
    _draw_box(ax_b, bx4 - 2.6, 77.2, 5.2, 4.4, ORANGE_BG, ORANGE_TXT, lw=0.7, radius=0.8, zorder=4)
    _draw_box(ax_b, bx5 - 2.6, 77.2, 5.2, 4.4, ORANGE_BG, ORANGE_TXT, lw=0.7, radius=0.8, zorder=4)
    ax_b.plot((bx4, bx4), (77.0, 74.0), color=ORANGE_TXT, linewidth=0.75, linestyle=":", zorder=3)
    ax_b.plot((bx5, bx5), (77.0, 74.0), color=ORANGE_TXT, linewidth=0.75, linestyle=":", zorder=3)
    # Angled bridge bonds from each nucleotide box into central Im+ badge
    ax_b.plot((bx4, bx_mid - 2.2), (81.8, 84.5), color=ORANGE_TXT, linewidth=1.0, zorder=4)
    ax_b.plot((bx5, bx_mid + 2.2), (81.8, 84.5), color=ORANGE_TXT, linewidth=1.0, zorder=4)
    ax_b.text(
        bx_mid,
        85.0,
        "Im$^+$",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        bbox=dict(boxstyle="round,pad=0.16", facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.6),
        zorder=5,
    )
    # Attack arrow from primer 3'-OH to incoming nucleotide
    _draw_arrow(ax_b, 39.8, 79.4, bx4 - 3.0, 79.4, GREEN_TXT, lw=1.0, zorder=5)
    ax_b.text(
        48.0,
        90.4,
        f"Imidazolium-bridged dinucleotide {_cite(65)}",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=5,
    )

    # Downstream 5'-activated short helper oligo (Ref. 64) over bases 6-8
    ax_b.plot((bx6 - 1.5, 89.0), (y_prim, y_prim), color=PURPLE, linewidth=1.6, solid_capstyle="round", zorder=3)
    ax_b.add_patch(Circle((bx6 - 1.5, y_prim), 1.35, facecolor=PURPLE, edgecolor=BLACK, linewidth=0.4, zorder=4))
    for bx in (bx6, bx7, bx8):
        ax_b.plot((bx, bx), (y_prim, y_prim - 3.2), color=PURPLE, linewidth=0.8, zorder=3)
        ax_b.plot((bx, bx), (y_tmpl + 3.6, y_prim - 3.6), color=GREY_BAND, linewidth=0.7, linestyle=":", zorder=2)
    ax_b.text(
        81.5,
        84.6,
        f"5′-activated\noligo {_cite(64)}",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        linespacing=1.08,
        zorder=5,
    )

    # Two concise highlight cards at bottom of Top zone (Refs. 64 & 63)
    _draw_box(ax_b, 2.2, 49.4, 46.6, 13.5, PURPLE_BG, PURPLE, lw=0.65, radius=1.2, zorder=2)
    ax_b.text(
        25.5,
        59.8,
        f"One-pot 4-letter copying {_cite(64)}",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=3,
    )
    ax_b.text(
        25.5,
        53.6,
        "Short 5′-activated oligos catalyse\n4-letter mixed-template copying",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=3,
    )

    _draw_box(ax_b, 51.2, 49.4, 46.6, 13.5, ORANGE_BG, ORANGE, lw=0.65, radius=1.2, zorder=2)
    ax_b.text(
        74.5,
        59.8,
        f"2-Aminoimidazole activation {_cite(63)}",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="center",
        va="center",
        zorder=3,
    )
    ax_b.text(
        74.5,
        53.6,
        "Speeds monomer addition &\ntrimer-assisted short copying",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=3,
    )

    # --- Bottom card: Shear-induced multilamellar vesicle division (Ref. 45) ---
    _draw_box(ax_b, 0.8, 1.5, 98.4, 43.2, "#F7F9FB", BLUE, lw=0.7, radius=1.8, zorder=1)
    ax_b.text(
        3.0,
        41.4,
        f"Shear-induced multilamellar vesicle growth & division {_cite(45)}",
        fontsize=6.3,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        zorder=3,
    )

    # Stage 1: Multilamellar vesicle with encapsulated RNA
    s1_x, s1_y = 14.2, 25.8
    for r_ring, fc_ring in ((7.8, BLUE_BG), (6.3, "#E6EEF7"), (4.8, LUMEN_BG)):
        ax_b.add_patch(Circle((s1_x, s1_y), r_ring, facecolor=fc_ring, edgecolor=BLUE, linewidth=0.75, zorder=2))
    _draw_wavy_rna(ax_b, s1_x - 3.0, s1_y + 1.4, 6.0, amp=0.7, cycles=2.0, color=GREEN_TXT, lw=0.95)
    _draw_wavy_rna(ax_b, s1_x - 2.6, s1_y - 1.5, 5.4, amp=0.7, cycles=2.0, color=GREEN_TXT, lw=0.95)
    ax_b.text(
        s1_x,
        12.4,
        "1. Multilamellar\nRNA vesicle",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    _draw_arrow(ax_b, 23.8, s1_y, 29.6, s1_y, BLUE_DARK, lw=1.0)

    # Stage 2: Growth and fluid-shear elongation into pearled filament
    s2_x, s2_y = 48.6, 25.8
    _draw_pearled_filament(ax_b, s2_x, s2_y, 16.0, 4.7, 1.15, 4.0, BLUE_BG, BLUE, 0.8, zorder=2)
    _draw_pearled_filament(ax_b, s2_x, s2_y, 14.2, 3.4, 0.85, 4.0, LUMEN_BG, BLUE, 0.65, zorder=3)
    for x_rna in (37.2, 46.0, 54.8):
        _draw_wavy_rna(ax_b, x_rna, s2_y, 5.2, amp=0.65, cycles=2.0, color=GREEN_TXT, lw=0.95, zorder=4)
    # Fluid shear indicator arrow above filament
    _draw_arrow(ax_b, 40.0, 34.4, 57.2, 34.4, GREY_TXT, lw=0.8)
    ax_b.text(48.6, 36.8, "Fluid shear", fontsize=6.0, color=DARK_GREY, ha="center", va="center", zorder=4)
    ax_b.text(
        s2_x,
        12.4,
        "2. Growth & shear\nelongation",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    _draw_arrow(ax_b, 67.2, s1_y, 73.0, s1_y, BLUE_DARK, lw=1.0)

    # Stage 3: Daughter vesicles retaining encapsulated RNA
    daughters = ((80.8, 29.4, 3.9), (89.5, 28.2, 3.7), (85.0, 21.3, 3.8))
    for dx, dy, dr in daughters:
        ax_b.add_patch(Circle((dx, dy), dr, facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.75, zorder=2))
        ax_b.add_patch(Circle((dx, dy), dr - 1.05, facecolor=LUMEN_BG, edgecolor=BLUE, linewidth=0.6, zorder=3))
        _draw_wavy_rna(ax_b, dx - 1.65, dy, 3.3, amp=0.55, cycles=1.5, color=GREEN_TXT, lw=0.9, zorder=4)
    ax_b.text(
        85.0,
        12.4,
        "3. Daughter vesicles\n(no RNA loss)",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    # Bottom caveat strip
    ax_b.text(
        50.0,
        4.4,
        f"Isolated modules: complete self-replicating protocell unachieved {_cite(45)}",
        fontsize=6.0,
        color=DARK_GREY,
        ha="center",
        va="center",
        zorder=4,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig51_2_protocell_rna_copying")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 51.2.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()