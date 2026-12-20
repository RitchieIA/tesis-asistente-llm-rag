"""Herramientas de cálculo deterministas (no se delegan al LLM).

Fórmulas del marco teórico (sección 2.2.1):
  Almacenamiento (TB) = Σ [tasa (Mbps) × 3600 × horas/día × días] ÷ (8 × 10⁶)
  Ancho de banda = Σ tasas de bits de las cámaras
  Consumo PoE = Σ consumo de las cámaras alimentadas por el equipo PoE
"""
from __future__ import annotations

from .modelos import ItemBOM, Producto

# Tasa de bits aproximada en H.264 según la guía de diseño de red de Hikvision
# (2 Mbps a 1,3 MP, 3 Mbps a 2 MP, 4 Mbps a 3 MP, 6 Mbps a 5 MP). 4 y 8 MP se
# interpolan. Las PTZ y ANPR usan un factor mayor por el movimiento de imagen.
TASA_H264_MBPS = {1: 2.0, 2: 3.0, 3: 4.0, 4: 5.0, 5: 6.0, 8: 8.0}
FACTOR_CODEC = {"h264": 1.0, "h265": 0.5}
FACTOR_TIPO = {"ptz": 1.5, "anpr": 1.5}


def tasa_bits_mbps(producto: Producto, codec: str = "h265") -> float:
    mp = producto.mp or 2
    base = TASA_H264_MBPS.get(mp) or TASA_H264_MBPS[min(TASA_H264_MBPS, key=lambda k: abs(k - mp))]
    return base * FACTOR_CODEC[codec] * FACTOR_TIPO.get(producto.tipo, 1.0)


def camaras_de(bom: list[ItemBOM], catalogo: dict[str, Producto]) -> list[tuple[Producto, int]]:
    return [
        (catalogo[i.codigo], i.cantidad)
        for i in bom
        if i.codigo in catalogo and catalogo[i.codigo].categoria == "camara"
    ]


def ancho_banda_mbps(bom, catalogo, codec: str = "h265") -> float:
    return sum(tasa_bits_mbps(p, codec) * n for p, n in camaras_de(bom, catalogo))


def almacenamiento_tb(mbps: float, horas_dia: int, dias: int) -> float:
    return mbps * 3600 * horas_dia * dias / (8 * 10**6)


def retencion_dias(capacidad_tb: float, mbps: float, horas_dia: int) -> float:
    por_dia = almacenamiento_tb(mbps, horas_dia, 1)
    return capacidad_tb / por_dia if por_dia else float("inf")


def consumo_poe_w(bom, catalogo) -> float:
    return sum((p.poe_w or 0) * n for p, n in camaras_de(bom, catalogo))


def capacidad_instalada_tb(bom, catalogo) -> float:
    return sum(
        (catalogo[i.codigo].capacidad_tb or 0) * i.cantidad
        for i in bom
        if i.codigo in catalogo and catalogo[i.codigo].categoria == "disco"
    )


def presupuesto_poe_w(bom, catalogo) -> float:
    return sum(
        (catalogo[i.codigo].presupuesto_poe_w or 0) * i.cantidad
        for i in bom
        if i.codigo in catalogo
    )
