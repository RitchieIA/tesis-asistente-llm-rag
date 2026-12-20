"""Genera la Figura 1 del artículo: arquitectura del asistente.

Uso: python paper/figures/make_figure1.py
Salida: paper/figures/figure1_architecture.png (300 dpi) y .pdf
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent

INK = "#1f2933"
LLM = "#dbe7f5"      # componentes neuronales (LLM)
SYM = "#e3f1e0"      # componentes simbólicos / deterministas
KB = "#fbeed5"       # base de conocimiento
IO = "#eeeeee"       # entrada / salida / humano


def box(ax, x, y, w, h, title, body, color):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=color, ec=INK, lw=1.0))
    ax.text(x + w / 2, y + h - 0.22, title, ha="center", va="top", fontsize=9.5,
            fontweight="bold", color=INK)
    ax.text(x + w / 2, y + h - 0.55, body, ha="center", va="top", fontsize=7.8,
            color=INK, linespacing=1.35)


def arrow(ax, p, q, text=None, rad=0.0, offset=(0, 0.12)):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, lw=1.0,
                                 color=INK, connectionstyle=f"arc3,rad={rad}"))
    if text:
        mx, my = (p[0] + q[0]) / 2 + offset[0], (p[1] + q[1]) / 2 + offset[1]
        ax.text(mx, my, text, ha="center", va="bottom", fontsize=7.2, color=INK, style="italic")


fig, ax = plt.subplots(figsize=(11, 5.6))
ax.set_xlim(0, 15.8)
ax.set_ylim(0, 7.6)
ax.axis("off")

# Fila superior: flujo principal
box(ax, 0.2, 4.3, 2.4, 2.4, "1. Client requirement",
    "Free text from interview,\nmessage or site visit\n(areas, purpose,\nretention, constraints)", IO)
box(ax, 3.2, 4.3, 2.6, 2.4, "2. Requirement parser",
    "LLM extracts a structured\nspecification (JSON):\nsites, points, DORI level,\nhours/day, retention days,\nconnectivity", LLM)
box(ax, 6.4, 4.3, 2.6, 2.4, "3. Design agent",
    "LLM in a ReAct loop:\nretrieves analogous cases,\nselects equipment,\ncalls tools, revises\nafter rule feedback", LLM)
box(ax, 10.3, 4.3, 2.4, 2.4, "5. Rule validator",
    "Channels, NVR bandwidth,\nPoE budget, switch ports,\ncable length, HDD bays,\nmissing accessories", SYM)
box(ax, 13.3, 4.3, 2.3, 2.4, "6. Proposal",
    "Technical description\nBill of materials\nCalculations\nQuotation\n(human review)", IO)

# Fila inferior: conocimiento y herramientas
box(ax, 3.2, 0.4, 2.6, 2.6, "Knowledge base (RAG)",
    "Product catalogue and\ndatasheets, ≥30 past\nproposals (2022–2026),\ndated price list,\ndesign guides, glossary", KB)
box(ax, 6.4, 0.4, 2.6, 2.6, "4. Deterministic tools",
    "Storage (TB)\nBandwidth (Mbps)\nPoE budget (W)\nPricing: qty × unit price\n+ labour + margin + tax", SYM)

arrow(ax, (2.6, 5.5), (3.2, 5.5))
arrow(ax, (5.8, 5.5), (6.4, 5.5), "spec")
arrow(ax, (9.0, 5.8), (10.3, 5.8), "draft BOM")
arrow(ax, (10.3, 5.0), (9.0, 5.0), "violations", offset=(0, -0.38))
arrow(ax, (12.7, 5.5), (13.3, 5.5), "valid")
arrow(ax, (5.8, 2.2), (6.9, 4.3), rad=-0.15)  # contexto recuperado
arrow(ax, (4.5, 3.0), (4.5, 4.3), "terms", offset=(-0.4, -0.15))
arrow(ax, (7.4, 4.3), (7.4, 3.0), "call", offset=(-0.35, -0.15))
arrow(ax, (8.0, 3.0), (8.0, 4.3), "result", offset=(0.42, -0.15))

# Leyenda
for i, (c, label) in enumerate([(LLM, "Neural (LLM)"), (SYM, "Symbolic / deterministic"),
                                (KB, "Company knowledge"), (IO, "Input / output")]):
    ax.add_patch(FancyBboxPatch((10.6, 2.45 - i * 0.55), 0.35, 0.3,
                                boxstyle="round,pad=0.01", fc=c, ec=INK, lw=0.8))
    ax.text(11.1, 2.6 - i * 0.55, label, va="center", fontsize=8, color=INK)

fig.tight_layout()
fig.savefig(OUT / "figure1_architecture.png", dpi=300)
fig.savefig(OUT / "figure1_architecture.pdf")
print("ok")
