"""Genera la Figura 1 del artículo: arquitectura del asistente.

Ancho de 180 mm, 300 dpi, RGB y texto de al menos 8 pt al tamaño final.

Uso: python paper/figures/make_figure1.py
Salida: paper/figures/figura1_arquitectura.png y .pdf
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
plt.rcParams["font.family"] = "DejaVu Sans"

INK = "#1f2933"
LLM = "#dbe7f5"      # componentes neuronales (LLM)
SYM = "#e3f1e0"      # componentes simbólicos / deterministas
KB = "#fbeed5"       # base de conocimiento
IO = "#eeeeee"       # entrada / salida

W_MM, H_MM = 180, 130
W_IN, H_IN = W_MM / 25.4, H_MM / 25.4
BW, BH = 1.93, 1.0            # tamaño de caja en pulgadas
COLS = [0.06, 2.58, 5.1]      # x de cada columna
ROWS = [4.0, 2.2, 0.4]      # y (borde inferior) de cada fila


def box(col, row, title, body, color):
    x, y = COLS[col], ROWS[row]
    ax.add_patch(FancyBboxPatch((x, y), BW, BH, boxstyle="round,pad=0.0,rounding_size=0.06",
                                fc=color, ec=INK, lw=0.8))
    ax.text(x + BW / 2, y + BH - 0.1, title, ha="center", va="top", fontsize=9,
            fontweight="bold", color=INK)
    ax.text(x + BW / 2, y + BH - 0.36, body, ha="center", va="top", fontsize=8,
            color=INK, linespacing=1.3)


def arrow(p, q, text=None, dx=0.0, dy=0.0, ha="center"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, lw=0.8, color=INK))
    if text:
        ax.text((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy, text, ha=ha, va="center",
                fontsize=8, color=INK, style="italic")


fig = plt.figure(figsize=(W_IN, H_IN))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W_IN)
ax.set_ylim(0, H_IN)
ax.axis("off")

box(0, 0, "1. Requerimiento",
    "Texto libre: mensaje, correo\no notas de visita (áreas,\npropósito, retención)", IO)
box(1, 0, "2. Intérprete",
    "El LLM extrae una\nespecificación JSON: puntos,\nnivel DORI, horas, retención", LLM)
box(2, 0, "Base de conocimiento",
    "Catálogo y fichas, ≥ 30\npropuestas, listas de precios\nfechadas, glosario (RAG)", KB)
box(0, 1, "4. Cálculo determinista",
    "Almacenamiento, ancho de\nbanda, PoE, cableado, precio\ncon mano de obra e IGV", SYM)
box(1, 1, "3. Agente de diseño",
    "LLM en ciclo ReAct: recupera\ncasos análogos, elige equipos,\nllama a las herramientas", LLM)
box(1, 2, "5. Validador de reglas",
    "Canales y ancho de banda del\nNVR, PoE, puertos, discos,\nlímite de 90 m, accesorios", SYM)
box(2, 2, "6. Propuesta",
    "Descripción, lista de\nmateriales, cálculos y\ncotización; revisión humana", IO)

cx = [c + BW / 2 for c in COLS]
top = [r + BH for r in ROWS]
mid = [r + BH / 2 for r in ROWS]

arrow((COLS[0] + BW, mid[0]), (COLS[1], mid[0]))
arrow((COLS[2], mid[0]), (COLS[1] + BW, mid[0]), "términos", dy=0.12)
arrow((cx[1], ROWS[0]), (cx[1], top[1]), "especificación", dx=0.08, ha="left")
arrow((COLS[2] + 0.35, ROWS[0]), (COLS[1] + BW, top[1] - 0.25), "contexto", dx=0.2, dy=0.05, ha="left")
arrow((COLS[1], mid[1] + 0.18), (COLS[0] + BW, mid[1] + 0.18), "llama", dy=0.12)
arrow((COLS[0] + BW, mid[1] - 0.18), (COLS[1], mid[1] - 0.18), "valores", dy=-0.12)
arrow((cx[1] - 0.3, ROWS[1]), (cx[1] - 0.3, top[2]), "borrador", dx=-0.08, ha="right")
arrow((cx[1] + 0.3, top[2]), (cx[1] + 0.3, ROWS[1]), "violaciones", dx=0.08, ha="left")
arrow((COLS[1] + BW, mid[2]), (COLS[2], mid[2]), "válida", dy=0.12)

# Leyenda (columna izquierda, fila inferior)
for i, (c, label) in enumerate([(LLM, "Neuronal (LLM)"), (SYM, "Simbólico / determinista"),
                                (KB, "Conocimiento de la empresa"), (IO, "Entrada / salida")]):
    y = ROWS[2] + BH - 0.12 - i * 0.25
    ax.add_patch(FancyBboxPatch((COLS[0] + 0.1, y - 0.08), 0.25, 0.16,
                                boxstyle="round,pad=0.0,rounding_size=0.03", fc=c, ec=INK, lw=0.6))
    ax.text(COLS[0] + 0.45, y, label, va="center", fontsize=8, color=INK)

fig.savefig(OUT / "figura1_arquitectura.png", dpi=300)
fig.savefig(OUT / "figura1_arquitectura.pdf")
print("ok")
