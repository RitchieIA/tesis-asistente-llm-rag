"""Pasos con el LLM (Claude): extracción del requerimiento y propuesta de equipos.

El LLM solo interpreta y elige códigos del catálogo; los cálculos y los precios
se hacen con código (``calculos``, ``reglas``, ``cotizacion``). Requiere la
variable ANTHROPIC_API_KEY o haber iniciado sesión con ``ant auth login``.
"""
from __future__ import annotations

import json
import os

from pydantic import BaseModel, Field

from .modelos import ItemBOM, Producto, PropuestaPasada, Requerimiento

MODELO = os.environ.get("ASISTENTE_MODELO", "claude-opus-5-5")
ESFUERZO = os.environ.get("ASISTENTE_ESFUERZO", "medium")


class _ListaEquipos(BaseModel):
    items: list[ItemBOM] = Field(description="Lista de equipos y materiales con códigos del catálogo")


class LLMNoDisponible(RuntimeError):
    pass


def _cliente():
    try:
        import anthropic
    except ImportError as e:  # pragma: no cover
        raise LLMNoDisponible("Instale el paquete 'anthropic' (pip install -r requirements.txt).") from e
    return anthropic.Anthropic()


def _consultar(sistema: str, usuario: str, formato: type[BaseModel]):
    """Llamada con salida estructurada validada por Pydantic.

    Se activa el respaldo del lado del servidor (``fallbacks="default"``): si el
    modelo declina la solicitud, la API la repite con otro modelo en la misma
    llamada.
    """
    cliente = _cliente()
    respuesta = cliente.beta.messages.parse(
        model=MODELO,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": ESFUERZO},
        system=sistema,
        messages=[{"role": "user", "content": usuario}],
        output_format=formato,
    )
    if respuesta.stop_reason == "refusal":
        raise LLMNoDisponible("El modelo declinó la solicitud.")
    if respuesta.parsed_output is None:
        raise LLMNoDisponible(f"Respuesta sin formato válido (stop_reason={respuesta.stop_reason}).")
    return respuesta.parsed_output


SISTEMA_EXTRACCION = """Eres un especialista en videovigilancia Hikvision de una empresa \
integradora en Cusco, Perú. Conviertes el pedido del cliente en un requerimiento \
estructurado. Agrupa las cámaras por zona o propósito. Usa tipo "ptz" solo si piden \
seguimiento o zoom, y "anpr" solo si piden lectura de placas. Si el cliente no dice un \
dato, deja el valor por defecto; no inventes cantidades."""


def extraer_requerimiento_llm(texto: str) -> Requerimiento:
    return _consultar(SISTEMA_EXTRACCION, f"Pedido del cliente:\n\n{texto}", Requerimiento)


SISTEMA_BOM = """Eres un especialista en videovigilancia Hikvision que arma la lista de \
equipos y materiales (BOM) de una propuesta. Usa SOLO códigos que aparecen en el catálogo. \
Toma como referencia las propuestas pasadas similares, pero ajusta las cantidades al \
requerimiento actual. Incluye cámaras, grabador, discos, switch PoE si hace falta, UPS, \
cable, kits por punto, gabinete y lo que pida el cliente (postes, enlace, monitor). \
No calcules precios: los pone el sistema. Justifica cada ítem en pocas palabras."""


def _catalogo_texto(catalogo: dict[str, Producto]) -> str:
    filas = []
    for p in catalogo.values():
        extra = {k: v for k, v in p.model_dump().items()
                 if k not in ("codigo", "descripcion", "categoria", "precio_usd") and v is not None}
        filas.append(f"- {p.codigo} | {p.categoria} | {p.descripcion} | {json.dumps(extra, ensure_ascii=False)}")
    return "\n".join(filas)


def _similares_texto(similares: list[PropuestaPasada]) -> str:
    bloques = []
    for s in similares:
        items = "\n".join(f"    {i.cantidad} × {i.codigo}" for i in s.items)
        bloques.append(f"<propuesta id=\"{s.id}\" cliente=\"{s.tipo_cliente}\">\n"
                       f"  Requerimiento: {s.requerimiento}\n  Equipos:\n{items}\n</propuesta>")
    return "\n".join(bloques)


def generar_bom_llm(
    texto: str, req: Requerimiento, similares: list[PropuestaPasada], catalogo: dict[str, Producto]
) -> list[ItemBOM]:
    usuario = (
        f"<catalogo>\n{_catalogo_texto(catalogo)}\n</catalogo>\n\n"
        f"<propuestas_similares>\n{_similares_texto(similares)}\n</propuestas_similares>\n\n"
        f"<pedido_cliente>\n{texto}\n</pedido_cliente>\n\n"
        f"<requerimiento_estructurado>\n{req.model_dump_json(indent=2)}\n</requerimiento_estructurado>\n\n"
        "Devuelve la lista de equipos y materiales."
    )
    return _consultar(SISTEMA_BOM, usuario, _ListaEquipos).items
