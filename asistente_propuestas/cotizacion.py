"""Paso 4: cotización. Los precios salen del catálogo vigente, nunca del LLM."""
from __future__ import annotations

from dataclasses import dataclass, field

from .modelos import Cotizacion, ItemBOM, LineaCotizacion, Producto

CATEGORIAS_EQUIPO = {"camara", "nvr", "disco", "switch", "ups", "red"}


@dataclass
class Tarifas:
    """Parámetros comerciales (ajustables con los datos de la empresa)."""

    igv: float = 0.18
    margen: float = 0.0  # los precios del catálogo ya son de venta
    mano_obra: dict[str, float] = field(default_factory=lambda: {
        "fija": 35.0,      # instalación por cámara fija
        "ptz": 60.0,
        "anpr": 60.0,
        "nvr": 60.0,       # configuración de grabador
        "poste": 40.0,
        "enlace": 50.0,
    })


def mano_de_obra(bom: list[ItemBOM], catalogo: dict[str, Producto], t: Tarifas) -> float:
    total = 0.0
    for i in bom:
        p = catalogo[i.codigo]
        if p.categoria == "camara":
            clave = p.tipo if p.tipo in ("ptz", "anpr") else "fija"
        elif p.categoria == "nvr":
            clave = "nvr"
        elif p.tipo in ("poste", "enlace"):
            clave = p.tipo
        else:
            continue
        total += t.mano_obra[clave] * i.cantidad
    return total


def cotizar(bom: list[ItemBOM], catalogo: dict[str, Producto], t: Tarifas | None = None) -> Cotizacion:
    t = t or Tarifas()
    lineas = []
    equipos = materiales = 0.0
    for i in bom:
        p = catalogo[i.codigo]
        precio = round(p.precio_usd * (1 + t.margen), 2)
        sub = round(precio * i.cantidad, 2)
        lineas.append(LineaCotizacion(codigo=p.codigo, descripcion=p.descripcion, categoria=p.categoria,
                                      cantidad=i.cantidad, precio_unit=precio, subtotal=sub))
        if p.categoria in CATEGORIAS_EQUIPO:
            equipos += sub
        else:
            materiales += sub
    mo = mano_de_obra(bom, catalogo, t)
    subtotal = round(equipos + materiales + mo, 2)
    igv = round(subtotal * t.igv, 2)
    return Cotizacion(lineas=lineas, equipos=round(equipos, 2), materiales=round(materiales, 2),
                      mano_obra=round(mo, 2), subtotal=subtotal, igv=igv, total=round(subtotal + igv, 2))
