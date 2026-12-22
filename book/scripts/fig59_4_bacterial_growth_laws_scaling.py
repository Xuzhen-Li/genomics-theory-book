#!/usr/bin/env python3
"""Figure 59.4: Scaling laws of metabolism and growth in Escherichia coli.

Illustrative theoretical figure grounded in Chapter 59 (Section 59.2.3,
refs 41, 42, 43, 48, 49) showing:
  (a) Phenomenological bacterial growth law: RNA/protein mass ratio rising
      linearly with growth rate across translation elongation rates.
  (b) Coarse-grained E. coli proteome allocation into fixed (phi_Q),
      ribosomal (phi_R), and metabolic/catabolic (phi_P) sectors across
      growth rates, with a note on overflow metabolism.

All curves are illustrative theoretical schematics (not raw empirical data).
"""

import argparse
import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

SEED = 20261126
MM = 1.0 / 25.4

# House palette
BLUE = "#1F72AE"
BLUE_TXT = "#145382"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
GREY_TXT = "#4D4D4D"
GREY_EDGE = "#8C8C8C"
BLUE_BG = "#DEE4F0"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#EFEFEF"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)

    def _lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Run automated typography, contrast, and layout gate, then save PNG + SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()
    margin_px = 2.0

    errors = []

    def _inspect_text(txt, ax_parent=None):
        if not txt.get_visible():
            return
        content = txt.get_text().strip()
        if not content:
            return
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fs:.2f} pt): {content!r}")

        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            bg = mcolors.to_hex(fc)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(
                f"Low WCAG contrast ({cr:.2f}:1) for {content!r} ({fg} on {bg})"
            )

        bb = txt.get_window_extent(renderer=renderer)
        if (
            bb.x0 < margin_px
            or bb.y0 < margin_px
            or bb.x1 > fig_w - margin_px
            or bb.y1 > fig_h - margin_px
        ):
            errors.append(
                f"Text outside figure bounds: {content!r} "
                f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) "
                f"vs ({fig_w}, {fig_h})"
            )

        if ax_parent is not None and ax_parent.axison:
            ax_bb = ax_parent.get_window_extent(renderer=renderer)
            if (
                bb.x0 < ax_bb.x0 - 1.0
                or bb.x1 > ax_bb.x1 + 1.0
                or bb.y0 < ax_bb.y0 - 1.0
                or bb.y1 > ax_bb.y1 + 1.0
            ):
                errors.append(f"Annotation crosses axes frame: {content!r}")

    for txt in fig.texts:
        _inspect_text(txt, ax_parent=None)

    for ax in fig.axes:
        _inspect_text(ax.title, ax_parent=None)
        _inspect_text(ax.xaxis.label, ax_parent=None)
        _inspect_text(ax.yaxis.label, ax_parent=None)
        for tick_lbl in ax.get_xticklabels() + ax.get_yticklabels():
            _inspect_text(tick_lbl, ax_parent=None)
        leg = ax.get_legend()
        if leg is not None:
            for txt in leg.get_texts():
                _inspect_text(txt, ax_parent=None)
        for txt in ax.texts:
            _inspect_text(txt, ax_parent=ax)

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    png_path = path_noext + ".png"
    svg_path = path_noext + ".svg"
    fig.savefig(png_path, dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.15)


def build_figure():
    """Construct the two-panel bacterial growth-law and proteome-allocation figure."""
    _ = np.random.default_rng(SEED)

    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "axes.titlesize": 8.0,
            "axes.labelsize": 8.0,
            "xtick.labelsize": 7.0,
            "ytick.labelsize": 7.0,
            "legend.fontsize": 6.2,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.92, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left")
    fig.text(0.515, 0.92, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left")

    # ------------------------------------------------------------------
    # Panel (a): Bacterial growth law (RNA/protein ratio vs. growth rate)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.088, 0.17, 0.385, 0.66))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    lam_high = np.linspace(0.15, 1.85, 80)
    lam_med = np.linspace(0.15, 1.40, 80)
    lam_low = np.linspace(0.15, 0.95, 80)

    r0 = 0.08
    r_high = r0 + 0.16 * lam_high
    r_med = r0 + 0.27 * lam_med
    r_low = r0 + 0.42 * lam_low

    ax_a.plot(
        lam_high,
        r_high,
        color=BLUE,
        lw=1.6,
        ls="-",
        label="High translation rate (baseline)",
    )
    ax_a.plot(
        lam_med,
        r_med,
        color=ORANGE,
        lw=1.5,
        ls="--",
        label="Moderate translation inhibition",
    )
    ax_a.plot(
        lam_low,
        r_low,
        color=RED,
        lw=1.5,
        ls=":",
        label="Strong translation inhibition",
    )

    # Illustrative markers along the linear growth-law trajectories
    for lam_pts, slope, col in (
        (np.array((0.35, 0.85, 1.35, 1.80)), 0.16, BLUE),
        (np.array((0.35, 0.75, 1.15, 1.38)), 0.27, ORANGE),
        (np.array((0.30, 0.58, 0.88)), 0.42, RED),
    ):
        ax_a.scatter(
            lam_pts,
            r0 + slope * lam_pts,
            s=14,
            color="white",
            edgecolor=col,
            linewidth=0.9,
            zorder=4,
        )

    ax_a.set_xlim(0.0, 2.0)
    ax_a.set_ylim(0.0, 0.64)
    ax_a.set_xticks((0.0, 0.5, 1.0, 1.5, 2.0))
    ax_a.set_yticks((0.0, 0.2, 0.4, 0.6))
    ax_a.set_xlabel(r"Growth rate, $\lambda$ ($\mathrm{h}^{-1}$)")
    ax_a.set_ylabel("RNA/protein mass ratio")
    ax_a.set_title(
        f"Bacterial growth law {_cite(43, 49)}",
        fontsize=8.0,
        pad=7,
    )

    ax_a.text(
        0.04,
        0.95,
        "Illustrative linear curves\n(steeper slope as translation slows)",
        transform=ax_a.transAxes,
        fontsize=6.0,
        color=GREY_TXT,
        ha="left",
        va="top",
    )

    leg_a = ax_a.legend(
        loc="lower right",
        frameon=False,
        fontsize=6.0,
        handlelength=1.8,
        labelspacing=0.35,
        borderpad=0.2,
    )
    for txt in leg_a.get_texts():
        txt.set_color("#222222")

    # ------------------------------------------------------------------
    # Panel (b): Coarse-grained proteome allocation vs. growth rate
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.588, 0.17, 0.385, 0.66))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    lam = np.linspace(0.0, 2.0, 100)
    phi_q = np.full_like(lam, 0.45)
    phi_r = 0.05 + 0.19 * lam
    phi_q_plus_r = phi_q + phi_r
    phi_total = np.ones_like(lam)

    ax_b.fill_between(lam, 0.0, phi_q, color=GREY_BG, edgecolor="none", zorder=1)
    ax_b.fill_between(lam, phi_q, phi_q_plus_r, color=BLUE_BG, edgecolor="none", zorder=1)
    ax_b.fill_between(
        lam, phi_q_plus_r, phi_total, color=GREEN_BG, edgecolor="none", zorder=1
    )

    ax_b.plot(lam, phi_q, color=GREY_EDGE, lw=0.9, zorder=2)
    ax_b.plot(lam, phi_q_plus_r, color=BLUE, lw=1.2, zorder=2)
    ax_b.plot(lam, phi_total, color=GREEN, lw=0.8, zorder=2)

    # Overflow metabolism threshold line
    lam_overflow = 1.05
    ax_b.axvline(lam_overflow, color=ORANGE, lw=1.0, ls="--", zorder=3)

    # Sector labels positioned cleanly inside each band
    ax_b.text(
        0.50,
        0.22,
        r"$\phi_Q$ (fixed /" + "\nhousekeeping)",
        fontsize=6.4,
        color="#333333",
        ha="center",
        va="center",
        zorder=4,
    )
    ax_b.text(
        1.48,
        0.61,
        r"$\phi_R$ (ribosomal)",
        fontsize=6.4,
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=4,
    )
    ax_b.text(
        0.52,
        0.79,
        r"$\phi_P$ (metabolic /" + "\ncatabolic)",
        fontsize=6.4,
        color=GREEN_TXT,
        ha="center",
        va="center",
        zorder=4,
    )

    # Overflow metabolism callout box in lower-right of phi_Q band
    ax_b.text(
        1.53,
        0.22,
        "Overflow metabolism\n"
        "Respiration has higher\n"
        "proteome cost than\n"
        f"fermentation {_cite(41)}",
        fontsize=6.0,
        color=ORANGE_TXT,
        ha="center",
        va="center",
        bbox=dict(
            boxstyle="round,pad=0.30",
            facecolor=ORANGE_BG,
            edgecolor=ORANGE,
            linewidth=0.6,
        ),
        zorder=5,
    )

    ax_b.set_xlim(0.0, 2.0)
    ax_b.set_ylim(0.0, 1.0)
    ax_b.set_xticks((0.0, 0.5, 1.0, 1.5, 2.0))
    ax_b.set_yticks((0.0, 0.2, 0.4, 0.6, 0.8, 1.0))
    ax_b.set_xlabel(r"Growth rate, $\lambda$ ($\mathrm{h}^{-1}$)")
    ax_b.set_ylabel(r"Proteome mass fraction ($\phi$)")
    ax_b.set_title(
        r"Proteome allocation in $\it{E.\ coli}$ " + _cite(41, 48),
        fontsize=8.0,
        pad=7,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure 59.4 (bacterial growth laws and proteome allocation)."
    )
    parser.add_argument(
        "outdir",
        nargs="?",
        default=".",
        help="Output directory for PNG and SVG files (default: current directory).",
    )
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    fig = build_figure()
    stem = "fig59_4_bacterial_growth_laws_scaling"
    check_and_save(fig, os.path.join(args.outdir, stem))
    plt.close(fig)


if __name__ == "__main__":
    main()