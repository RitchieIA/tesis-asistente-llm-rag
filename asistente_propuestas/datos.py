"""Carga del catálogo de precios y de las propuestas pasadas."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from .modelos import Producto, PropuestaPasada

RAIZ = Path(__file__).resolve().parent.parent
DATOS_EJEMPLO = RAIZ / "datos" / "ejemplo"


def cargar_catalogo(ruta: str | Path = DATOS_EJEMPLO / "catalogo.csv") -> dict[str, Producto]:
    catalogo: dict[str, Producto] = {}
    with open(ruta, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            limpio = {k: v for k, v in fila.items() if v not in ("", None)}
            producto = Producto.model_validate(limpio)
            catalogo[producto.codigo] = producto
    return catalogo


def cargar_propuestas(ruta: str | Path = DATOS_EJEMPLO / "propuestas.json") -> list[PropuestaPasada]:
    with open(ruta, encoding="utf-8") as f:
        return [PropuestaPasada.model_validate(p) for p in json.load(f)]
