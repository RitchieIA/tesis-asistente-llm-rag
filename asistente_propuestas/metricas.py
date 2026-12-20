"""Métricas de evaluación (sección 2.2.7 del proyecto de tesis).

- Lista de equipos: precisión, exhaustividad y F1 por ítem frente a la lista del
  especialista. Se puede comparar por código exacto o por categoría/tipo (cuando
  el especialista usa un modelo equivalente) y con o sin cantidades.
- Monto: error porcentual absoluto medio, MAPE = (100/n) Σ |Aᵢ − Fᵢ| / |Aᵢ|.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Literal

from .modelos import ItemBOM, Producto

Nivel = Literal["codigo", "tipo"]


@dataclass
class PRF:
    precision: float
    exhaustividad: float
    f1: float


def _clave(item: ItemBOM, nivel: Nivel, catalogo: dict[str, Producto] | None) -> str:
    if nivel == "codigo" or catalogo is None or item.codigo not in catalogo:
        return item.codigo
    p = catalogo[item.codigo]
    return f"{p.categoria}/{p.tipo}"


def prf_items(
    generado: Iterable[ItemBOM],
    referencia: Iterable[ItemBOM],
    nivel: Nivel = "codigo",
    con_cantidad: bool = False,
    catalogo: dict[str, Producto] | None = None,
) -> PRF:
    g: Counter[str] = Counter()
    r: Counter[str] = Counter()
    for i in generado:
        g[_clave(i, nivel, catalogo)] += i.cantidad if con_cantidad else 1
    for i in referencia:
        r[_clave(i, nivel, catalogo)] += i.cantidad if con_cantidad else 1
    if not con_cantidad:  # conjunto de ítems: cada clave cuenta una vez
        g = Counter(set(g))
        r = Counter(set(r))
    aciertos = sum((g & r).values())
    p = aciertos / sum(g.values()) if g else 0.0
    rr = aciertos / sum(r.values()) if r else 0.0
    f1 = 2 * p * rr / (p + rr) if p + rr else 0.0
    return PRF(p, rr, f1)


def error_porcentual(real: float, generado: float) -> float:
    return abs(real - generado) / abs(real) * 100


def mape(reales: list[float], generados: list[float]) -> float:
    if len(reales) != len(generados) or not reales:
        raise ValueError("Las listas deben tener el mismo largo y no estar vacías.")
    return sum(error_porcentual(a, f) for a, f in zip(reales, generados)) / len(reales)
