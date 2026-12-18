"""Chapter 34 figures: germinal-centre clonal selection, RAG domestication, and bacterial antiphage homologues.

Usage: python -B ch34_immune_receptor_figures.py OUTDIR
The output file names follow the figure numbers in the chapter, which are ordered by appearance:
fig34_2 (germinal centre clonal selection), fig34_3 (RAG domestication from Transib),
fig34_4 (bacterial antiphage pathways and metazoan homologues).
Figure 34.1 is a published figure and is not drawn by this script.
All three figures are schematics drawn for this book; they are not data.
Figure 34.2. Panel a: cycling between the dark zone, where B cells proliferate and AID initiates somatic
hypermutation, and the light zone, where follicular helper T cells select clones in proportion to the antigen
they capture and present. Panel b: stringent affinity selection leaves few dominant clones, whereas selection
against complex antigens is permissive and keeps many clones, as seen in diversified human B-cell lineages.
Figure 34.3. Panel a: a Transib transposon, the lancelet ProtoRAG transposon with tail-to-tail RAG1-like and
RAG2-like genes, RSS-like terminal inverted repeats and target-site duplications, and the jawed-vertebrate
RAG1-RAG2 recombinase acting on a 12-RSS and a 23-RSS. Panel b: transposition activity retained after the
jawed-vertebrate changes in RAG1 (arginine 848) and RAG2 (acidic region), together more than 1,000-fold lower.
Figure 34.4. Panel a: bacterial CBASS-type defence with a CD-NTase and a STING homologue, the oyster TIR-STING
fusion, and metazoan STING. Panel b: further homologous modules in bacterial antiphage defence and animal
innate immunity.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch, Circle, Polygon
from matplotlib.lines import Line2D
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()


def arrow(ax, p0, p1, color="#333333", lw=0.9, rad=0.0, ms=8, ls="-"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                                 linestyle=ls, connectionstyle="arc3,rad=%s" % rad, shrinkA=1, shrinkB=1, zorder=2))


def box(ax, x, y, w, h, fc, ec, text="", fs=7, tc="#000000", bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=ec, lw=0.7, zorder=3))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
                fontweight="bold" if bold else "normal", zorder=4, linespacing=1.25)


def canvas(width_mm=160, height_mm=76):
    fig = plt.figure(figsize=(width_mm * bs.MM, height_mm * bs.MM))
    return fig


# ---------------------------------------------------------------- Figure 34.2
fig = canvas(160, 78)
a1 = fig.add_axes([0.01, 0.03, 0.50, 0.88])
a2 = fig.add_axes([0.60, 0.17, 0.38, 0.68])
a1.set_xlim(0, 10)
a1.set_ylim(0, 10)
a1.set_xticks([])
a1.set_yticks([])
a1.axis("off")
a1.set_title("Germinal centre cycling", fontsize=8)
a1.add_patch(FancyBboxPatch((1.6, 5.3), 6.8, 3.0, boxstyle="round,pad=0,rounding_size=0.2",
                            fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.7, zorder=2))
a1.add_patch(FancyBboxPatch((1.6, 1.6), 6.8, 3.0, boxstyle="round,pad=0,rounding_size=0.2",
                            fc="#FDEBD8", ec=bs.ORANGE_TXT, lw=0.7, zorder=2))
a1.text(5.0, 7.75, "Dark zone", ha="center", va="center", fontsize=7.5, fontweight="bold", color=bs.BLUE, zorder=4)
a1.text(5.0, 6.75, "proliferation and", ha="center", va="center", fontsize=6.5, zorder=4)
a1.text(5.0, 6.15, "AID-initiated hypermutation", ha="center", va="center", fontsize=6.5, zorder=4)
a1.text(5.0, 3.95, "Light zone", ha="center", va="center", fontsize=7.5, fontweight="bold", color=bs.ORANGE_TXT, zorder=4)
a1.text(5.0, 3.0, "selection by T follicular", ha="center", va="center", fontsize=6.5, zorder=4)
a1.text(5.0, 2.4, "helper cells by antigen captured", ha="center", va="center", fontsize=6.5, zorder=4)
arrow(a1, (7.2, 5.25), (7.2, 4.65), bs.BLUE, lw=1.1, ms=9)
arrow(a1, (2.8, 4.65), (2.8, 5.25), bs.ORANGE_TXT, lw=1.1, ms=9)
a1.text(7.45, 4.95, "migration", ha="left", va="center", fontsize=6, color="#333333", zorder=4)
a1.text(2.55, 4.95, "return", ha="right", va="center", fontsize=6, color="#333333", zorder=4)
arrow(a1, (8.3, 1.75), (9.3, 0.75), bs.GREEN_TXT, lw=1.0)
a1.text(9.35, 0.45, "plasma cells, memory B cells", ha="right", va="center", fontsize=6.5, color=bs.GREEN_TXT)

clones = ["C1", "C2", "C3", "C4", "C5", "C6"]
stringent = [0.62, 0.20, 0.08, 0.05, 0.03, 0.02]
permissive = [0.24, 0.21, 0.17, 0.15, 0.13, 0.10]
xc = np.arange(6)
w = 0.4
a2.bar(xc - w / 2, stringent, width=w, color=bs.BLUE, label="stringent affinity selection")
a2.bar(xc + w / 2, permissive, width=w, color=bs.ORANGE, label="permissive selection,\ncomplex antigen")
a2.set_xticks(xc)
a2.set_xticklabels(clones)
a2.set_xlabel("B-cell clone")
a2.set_ylabel("Share of the response")
a2.set_ylim(0, 0.85)
a2.set_title("Clonal diversity (illustrative)", fontsize=8)
a2.legend(frameon=False, fontsize=6.5, loc="upper right")
a1.text(0.0, 1.0, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.17, 1.05, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig34_2_germinal_centre_clonal_selection"))

# ---------------------------------------------------------------- Figure 34.3
fig = canvas(160, 76)
a1 = fig.add_axes([0.01, 0.03, 0.62, 0.90])
a2 = fig.add_axes([0.72, 0.18, 0.26, 0.66])
a1.set_xlim(0, 12)
a1.set_ylim(0, 10)
a1.set_xticks([])
a1.set_yticks([])
a1.axis("off")
a1.set_title("From transposon to recombinase", fontsize=8)


def tir(ax, x, y, direction, color="#333333"):
    # terminal inverted repeat drawn as a triangle
    if direction == "right":
        pts = [(x, y - 0.28), (x, y + 0.28), (x + 0.45, y)]
    else:
        pts = [(x + 0.45, y - 0.28), (x + 0.45, y + 0.28), (x, y)]
    ax.add_patch(Polygon(pts, closed=True, fc=color, ec=color, zorder=4))


def gene(ax, x, y, w, label, fc, ec, direction="right"):
    ax.add_patch(Rectangle((x, y - 0.32), w, 0.64, fc=fc, ec=ec, lw=0.7, zorder=3))
    ax.text(x + w / 2, y, label, ha="center", va="center", fontsize=6.5, zorder=5)


rows = [8.0, 5.2, 2.4]
a1.text(0.1, 9.2, "Transib transposon", fontsize=7, fontweight="bold", va="center")
tir(a1, 0.3, rows[0], "right")
gene(a1, 1.2, rows[0], 4.2, "Transib transposase", "#E8E8E8", "#555555")
tir(a1, 5.9, rows[0], "left")
a1.plot([0.1, 0.3], [rows[0], rows[0]], color="#333333", lw=0.8)
a1.plot([6.35, 6.6], [rows[0], rows[0]], color="#333333", lw=0.8)
a1.text(7.0, rows[0], "terminal inverted repeats", fontsize=6.5, va="center")

a1.text(0.1, 6.4, "Lancelet ProtoRAG transposon", fontsize=7, fontweight="bold", va="center")
tir(a1, 0.3, rows[1], "right", bs.PURPLE)
gene(a1, 1.2, rows[1], 2.4, "RAG1-like", bs.BLUE_BG, bs.BLUE)
gene(a1, 3.8, rows[1], 2.4, "RAG2-like", "#FDEBD8", bs.ORANGE_TXT)
tir(a1, 6.4, rows[1], "left", bs.PURPLE)
a1.text(7.1, rows[1] + 0.25, "RSS-like terminal", fontsize=6.5, va="center")
a1.text(7.1, rows[1] - 0.3, "inverted repeats", fontsize=6.5, va="center")
a1.text(3.7, rows[1] - 0.75, "tail-to-tail genes; 5-bp target-site duplications", fontsize=6.5, ha="center", va="center", color="#333333")

a1.text(0.1, 3.6, "Jawed-vertebrate V(D)J recombinase", fontsize=7, fontweight="bold", va="center")
gene(a1, 0.4, rows[2], 2.2, "RAG1", bs.BLUE_BG, bs.BLUE)
gene(a1, 2.8, rows[2], 2.2, "RAG2", "#FDEBD8", bs.ORANGE_TXT)
a1.text(5.3, rows[2], "(RAG1–RAG2)₂", fontsize=7, va="center")
# substrate
y3 = rows[2] - 1.25
a1.plot([0.4, 6.2], [y3, y3], color="#333333", lw=0.8, zorder=2)
tir(a1, 1.6, y3, "right", bs.PURPLE)
tir(a1, 4.3, y3, "left", bs.PURPLE)
a1.add_patch(Rectangle((2.1, y3 - 0.2), 0.7, 0.4, fc="#FFFFFF", ec="#333333", lw=0.6, zorder=3))
a1.add_patch(Rectangle((3.5, y3 - 0.2), 0.7, 0.4, fc="#FFFFFF", ec="#333333", lw=0.6, zorder=3))
a1.text(2.45, y3, "12", ha="center", va="center", fontsize=6, zorder=5)
a1.text(3.85, y3, "23", ha="center", va="center", fontsize=6, zorder=5)
a1.text(6.4, y3, "12-RSS and 23-RSS substrate", fontsize=6.5, va="center")
arrow(a1, (6.4, rows[0] - 0.55), (6.4, rows[1] + 0.55), "#777777", lw=0.8)
arrow(a1, (6.4, rows[1] - 1.15), (6.4, rows[2] + 0.55), "#777777", lw=0.8)

labels = ["ancestral-type\nactivity", "RAG1 R848\nchange", "RAG2 acidic\nregion", "both\nchanges"]
vals = [1.0, 0.08, 0.05, 0.0008]
xa = np.arange(4)
a2.bar(xa, vals, width=0.62, color=[bs.GREY_BAND, bs.BLUE, bs.ORANGE, bs.GREEN])
a2.set_yscale("log")
a2.set_xticks(xa)
a2.set_xticklabels(["ancestral\ntype", "RAG1\nR848", "RAG2\nacidic", "both"], fontsize=6.5, rotation=0)
a2.set_ylabel("Transposition activity (relative)")
a2.set_xlabel("Change present", fontsize=7)
a2.set_ylim(1e-4, 5)
a2.set_title("Domestication (illustrative)", fontsize=8)
a2.text(3, 0.0016, ">1,000×\nlower", ha="center", va="bottom", fontsize=6.5)
a1.text(0.0, 1.0, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.30, 1.06, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig34_3_rag_domestication_transib"))

# ---------------------------------------------------------------- Figure 34.4
fig = canvas(160, 80)
a1 = fig.add_axes([0.01, 0.02, 0.56, 0.92])
a2 = fig.add_axes([0.60, 0.08, 0.39, 0.80])
a1.set_xlim(0, 10)
a1.set_ylim(0, 10)
a1.set_xticks([])
a1.set_yticks([])
a1.axis("off")
a1.set_title("STING-family signalling", fontsize=8)


def domain(ax, x, y, w, label, fc, ec):
    ax.add_patch(Rectangle((x, y - 0.33), w, 0.66, fc=fc, ec=ec, lw=0.7, zorder=3))
    ax.text(x + w / 2, y, label, ha="center", va="center", fontsize=6.5, zorder=5)


rows = [8.3, 6.3, 4.3]
a1.text(0.1, 9.3, "Bacterial CBASS defence island", fontsize=7, fontweight="bold", va="center")
domain(a1, 0.3, rows[0], 2.6, "CD-NTase", "#E8E8E8", "#555555")
domain(a1, 3.3, rows[0], 2.2, "STING", bs.BLUE_BG, bs.BLUE)
a1.text(5.8, rows[0] + 0.3, "cyclic dinucleotide →", fontsize=6.5, va="center")
a1.text(5.8, rows[0] - 0.3, "TIR effector, NAD+ loss", fontsize=6.5, va="center")

a1.text(0.1, 7.3, "Oyster Crassostrea gigas", fontsize=7, fontweight="bold", va="center")
domain(a1, 0.3, rows[1], 1.8, "TIR", "#F6DEDE", bs.RED)
domain(a1, 2.1, rows[1], 2.2, "STING", bs.BLUE_BG, bs.BLUE)
a1.text(4.6, rows[1], "TIR–STING fusion", fontsize=6.5, va="center")

a1.text(0.1, 5.3, "Metazoan STING", fontsize=7, fontweight="bold", va="center")
domain(a1, 0.3, rows[2], 2.2, "STING", bs.BLUE_BG, bs.BLUE)
a1.text(2.8, rows[2] + 0.3, "cyclic dinucleotide →", fontsize=6.5, va="center")
a1.text(2.8, rows[2] - 0.3, "antiviral transcription, autophagy", fontsize=6.5, va="center")
a1.text(0.3, 2.9, "Shared STING domain links bacterial antiphage defence\nand animal innate immunity.", fontsize=6.5, va="top", color="#333333", linespacing=1.3)

mods = ["Thoeris\nTIR", "gasdermin", "viperin", "NACHT\nreceptor"]
bact = [1, 1, 1, 1]
anim = [1, 1, 1, 1]
a2.set_xlim(0, 10)
a2.set_ylim(0, 10)
a2.set_xticks([])
a2.set_yticks([])
a2.axis("off")
a2.set_title("Other homologous modules", fontsize=8)
a2.text(4.6, 9.0, "bacteria", ha="center", va="center", fontsize=6.5, fontweight="bold")
a2.text(8.0, 9.0, "animals", ha="center", va="center", fontsize=6.5, fontweight="bold")
for k, m in enumerate(mods):
    y = 7.6 - 1.8 * k
    a2.text(0.1, y, m, ha="left", va="center", fontsize=6.5, linespacing=1.2)
    box(a2, 3.4, y - 0.55, 2.4, 1.1, "#E8E8E8", "#555555", "antiphage", fs=6.5)
    box(a2, 6.8, y - 0.55, 2.4, 1.1, bs.BLUE_BG, bs.BLUE, "innate", fs=6.5)
    a2.plot([5.8, 6.8], [y, y], color="#777777", lw=0.8, ls="--", zorder=2)
a1.text(0.0, 1.0, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.02, 1.02, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig34_4_antiphage_innate_homologues"))
