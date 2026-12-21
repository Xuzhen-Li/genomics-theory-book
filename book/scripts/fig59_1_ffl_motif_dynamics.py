#!/usr/bin/env python3
"""
Figure 59.1 (v2): Dynamical responses of feed-forward loop motifs in Escherichia coli.

Schematic and illustrative theoretical curves grounded in Chapter 59 (refs 24, 25):
  - Panel (a): Wiring diagrams of a coherent feed-forward loop (C1-FFL, sign-sensitive
    delay element, L-arabinose system, ref 25) and an incoherent type-1 feed-forward loop
    (I1-FFL, accelerated turn-on and pulse generator, gal system, ref 24).
  - Panel (b): Illustrative normalized GFP reporter kinetics to a step input comparing
    intact coherent and incoherent FFLs against a disrupted-loop control.
Revision v2: Raised Panel (b) y-limit and repositioned legend and annotations so there
is zero overlap between legend, curves, and text labels.
Note: Curves are theoretical/illustrative schematics, not raw empirical datasets.
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from matplotlib.colors import to_rgba

MM = 1.0 / 25.4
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
ORANGE_BG = "#FDF3E7"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(rgba):
    r, g, b, _ = rgba
    def _lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(to_rgba(fg))
    l2 = _rel_lum(to_rgba(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w_px = fig.get_figwidth() * fig.dpi
    fig_h_px = fig.get_figheight() * fig.dpi
    issues = []

    for txt in fig.findobj(matplotlib.text.Text):
        if not txt.get_visible() or not txt.get_text().strip():
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            issues.append(f"Font too small ({fs:.2f}pt): {txt.get_text()!r}")
        bg = "white"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            _, _, _, alpha = to_rgba(fc)
            if alpha > 0.5:
                bg = fc
        cr = _contrast_ratio(txt.get_color(), bg)
        if cr < 4.5:
            issues.append(f"Low contrast ({cr:.2f}): {txt.get_text()!r}")
        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w_px - 2 or bb.y1 > fig_h_px - 2:
            issues.append(f"Out of bounds: {txt.get_text()!r}")

    if issues:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(issues))

    fig.savefig(path_noext + ".png", dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(path_noext + ".svg", bbox_inches="tight", pad_inches=0.15)


def _draw_node(ax, cx, cy, label, facecolor, edgecolor, radius=0.055):
    circ = Circle((cx, cy), radius, facecolor=facecolor, edgecolor=edgecolor, linewidth=1.0, zorder=4)
    ax.add_patch(circ)
    ax.text(cx, cy, label, fontsize=7.5, fontweight="bold", color="#1A1A1A",
            ha="center", va="center", zorder=5)


def _draw_activation(ax, p1, p2, color, rad=0.0):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=1.1, zorder=3
    )
    ax.add_patch(arr)


def _draw_repression(ax, p1, p2, color, rad=0.0):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle="|-|,widthA=0.0,widthB=3.0",
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=1.1, zorder=3
    )
    ax.add_patch(arr)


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

    # Panel labels
    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color="#111111")
    fig.text(0.495, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # -------------------------------------------------------------------------
    # Panel (a): Feed-forward loop wiring schematics
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.02, 0.06, 0.45, 0.84))
    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.axis("off")

    ax_a.text(0.50, 0.97, "Feed-forward loop wiring motifs",
              fontsize=8.0, fontweight="bold", ha="center", va="top", color="#111111")

    # Top box: Coherent FFL (L-arabinose, ref 25)
    box_top = FancyBboxPatch((0.03, 0.51), 0.94, 0.39, boxstyle="round,pad=0.02",
                             facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.7, zorder=1)
    ax_a.add_patch(box_top)
    ax_a.text(0.06, 0.87, f"Coherent FFL {_cite(25)}",
              fontsize=7.2, fontweight="bold", color=BLUE, ha="left", va="top")
    ax_a.text(0.06, 0.78, "L-arabinose system\nSign-sensitive delay:\ndelays ON, rapid OFF",
              fontsize=6.3, color="#222222", ha="left", va="top", linespacing=1.35)

    _draw_node(ax_a, 0.60, 0.81, "X", "white", BLUE, radius=0.055)
    _draw_node(ax_a, 0.84, 0.70, "Y", "white", BLUE, radius=0.055)
    _draw_node(ax_a, 0.60, 0.59, "Z", "white", BLUE, radius=0.055)
    _draw_activation(ax_a, (0.65, 0.79), (0.79, 0.72), BLUE)
    _draw_activation(ax_a, (0.79, 0.68), (0.65, 0.61), BLUE)
    _draw_activation(ax_a, (0.60, 0.75), (0.60, 0.65), BLUE)
    ax_a.text(0.72, 0.70, "+", fontsize=7.0, fontweight="bold", color=BLUE, ha="center", va="center")

    # Bottom box: Incoherent type-1 FFL (gal, ref 24)
    box_bot = FancyBboxPatch((0.03, 0.04), 0.94, 0.39, boxstyle="round,pad=0.02",
                             facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.7, zorder=1)
    ax_a.add_patch(box_bot)
    ax_a.text(0.06, 0.40, f"Incoherent type-1 FFL {_cite(24)}",
              fontsize=7.2, fontweight="bold", color=ORANGE_TXT, ha="left", va="top")
    ax_a.text(0.06, 0.31, r"Galactose ($\it{gal}$) system" + "\nAccelerated turn-on &\ntransient pulse",
              fontsize=6.3, color="#222222", ha="left", va="top", linespacing=1.35)

    _draw_node(ax_a, 0.60, 0.34, "X", "white", ORANGE_TXT, radius=0.055)
    _draw_node(ax_a, 0.84, 0.23, "Y", "white", ORANGE_TXT, radius=0.055)
    _draw_node(ax_a, 0.60, 0.12, "Z", "white", ORANGE_TXT, radius=0.055)
    _draw_activation(ax_a, (0.65, 0.32), (0.79, 0.25), ORANGE_TXT)
    _draw_repression(ax_a, (0.79, 0.21), (0.66, 0.14), RED)
    _draw_activation(ax_a, (0.60, 0.28), (0.60, 0.18), ORANGE_TXT)
    ax_a.text(0.75, 0.14, "represses", fontsize=6.0, color=RED_TXT, ha="left", va="center")

    # -------------------------------------------------------------------------
    # Panel (b): Illustrative GFP reporter time-series kinetics
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.56, 0.16, 0.40, 0.72))
    t = np.linspace(0.0, 10.0, 400)
    t_on = 1.8
    t_off = 6.8

    # Step input shading
    ax_b.axvspan(t_on, t_off, color=GREY_LIGHT, alpha=0.9, zorder=0)
    ax_b.text(1.95, 1.48, "Step input\nON (cAMP)", fontsize=6.1,
              color=GREY_TXT, ha="left", va="top", linespacing=1.2)

    # Disrupted-loop control (simple first-order response)
    ctrl = np.zeros_like(t)
    on_mask = (t >= t_on) & (t < t_off)
    off_mask = t >= t_off
    ctrl[on_mask] = 1.0 - np.exp(-(t[on_mask] - t_on) / 1.1)
    val_ctrl_off = 1.0 - np.exp(-(t_off - t_on) / 1.1)
    ctrl[off_mask] = val_ctrl_off * np.exp(-(t[off_mask] - t_off) / 0.8)

    # Coherent FFL (delayed turn-on, rapid shut-off)
    t_delay = 2.9
    coh = np.zeros_like(t)
    coh_on = (t >= t_delay) & (t < t_off)
    coh[coh_on] = 1.0 - np.exp(-(t[coh_on] - t_delay) / 0.95)
    val_coh_off = 1.0 - np.exp(-(t_off - t_delay) / 0.95)
    coh[off_mask] = val_coh_off * np.exp(-(t[off_mask] - t_off) / 0.75)

    # Incoherent type-1 FFL (accelerated turn-on + pulse)
    inc = np.zeros_like(t)
    dt_on = t[on_mask] - t_on
    inc[on_mask] = (1.0 - np.exp(-dt_on / 0.38)) * (0.72 + 0.42 * np.exp(-dt_on / 1.4))
    val_inc_off = (1.0 - np.exp(-(t_off - t_on) / 0.38)) * (0.72 + 0.42 * np.exp(-(t_off - t_on) / 1.4))
    inc[off_mask] = val_inc_off * np.exp(-(t[off_mask] - t_off) / 0.75)

    ax_b.plot(t, ctrl, color=GREY_TXT, linestyle="--", linewidth=1.2,
              label="Disrupted-loop control")
    ax_b.plot(t, coh, color=BLUE, linewidth=1.6,
              label=f"Coherent FFL (L-arabinose) {_cite(25)}")
    ax_b.plot(t, inc, color=ORANGE, linewidth=1.6,
              label=r"Incoherent FFL ($\it{gal}$) " + _cite(24))

    # Non-overlapping kinetic annotations
    ax_b.annotate("Sign-sensitive\ndelay", xy=(3.1, 0.22), xytext=(3.8, 0.08),
                  fontsize=6.1, color=BLUE, ha="left", va="bottom",
                  arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7))
    ax_b.annotate("Accelerated\nturn-on", xy=(2.05, 0.33), xytext=(0.12, 0.62),
                  fontsize=6.1, color=ORANGE_TXT, ha="left", va="center",
                  arrowprops=dict(arrowstyle="->", color=ORANGE_TXT, lw=0.7))

    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(-0.05, 1.54)
    ax_b.set_xticks((0, 2, 4, 6, 8, 10))
    ax_b.set_yticks((0.0, 0.5, 1.0))
    ax_b.set_xlabel("Time (illustrative units)", fontsize=7.5)
    ax_b.set_ylabel("Normalized GFP response", fontsize=7.5)
    ax_b.set_title(r"Illustrative $\it{E. coli}$ GFP kinetics (schematic)",
                   fontsize=7.8, fontweight="bold", pad=6)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.tick_params(labelsize=6.8)
    ax_b.legend(loc="upper right", frameon=True, facecolor="white",
                edgecolor=GREY_BAND, fontsize=6.0, bbox_to_anchor=(1.0, 1.0))

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig59_1_ffl_motif_dynamics")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 59.1 (v2)")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory for PNG and SVG")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()