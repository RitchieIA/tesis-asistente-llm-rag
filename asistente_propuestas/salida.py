"""Paso 5: salida de la propuesta técnico-económica en Markdown."""
from __future__ import annotations

from datetime import date

from .modelos import Propuesta


def _usd(x: float) -> str:
    return f"USD {x:,.2f}"


def propuesta_markdown(p: Propuesta, empresa: str = "Qosqo Tech") -> str:
    r, c, k = p.requerimiento, p.calculos, p.cotizacion
    lineas = [
        "# Propuesta técnico-económica de videovigilancia",
        "",
        f"**Empresa:** {empresa}  ",
        f"**Fecha:** {date.today().isoformat()}  ",
        f"**Generada por:** asistente LLM + RAG (modo {p.modo})",
        "",
        "## 1. Requerimiento del cliente",
        "",
        f"> {p.requerimiento_texto.strip()}",
        "",
        "| Zona | Cant. | Ubicación | Tipo | MP | Color noche |",
        "|---|---:|---|---|---:|---|",
    ]
    for pt in r.puntos:
        lineas.append(f"| {pt.descripcion} | {pt.cantidad} | {pt.ubicacion} | {pt.tipo} | "
                      f"{pt.resolucion_mp or '-'} | {'sí' if pt.color_noche else 'no'} |")
    lineas += [
        "",
        f"Grabación {r.horas_grabacion_dia} h/día, retención pedida {r.dias_retencion} días.",
        "",
        "## 2. Cálculos de diseño",
        "",
        f"- Ancho de banda hacia el grabador: **{c.ancho_banda_mbps:.1f} Mbps**",
        f"- Almacenamiento requerido: **{c.almacenamiento_tb:.2f} TB**; instalado: {c.capacidad_instalada_tb:.0f} TB "
        f"(retención estimada {c.retencion_estimada_dias:.0f} días)",
        f"- Consumo PoE de cámaras: **{c.consumo_poe_w:.0f} W** de {c.presupuesto_poe_w:.0f} W disponibles",
        "",
        "## 3. Lista de equipos, materiales y cotización",
        "",
        "| Código | Descripción | Cant. | P. unit. | Subtotal |",
        "|---|---|---:|---:|---:|",
    ]
    for ln in k.lineas:
        lineas.append(f"| {ln.codigo} | {ln.descripcion} | {ln.cantidad} | {ln.precio_unit:,.2f} | {ln.subtotal:,.2f} |")
    lineas += [
        "",
        f"| Concepto | Monto |",
        "|---|---:|",
        f"| Equipos | {_usd(k.equipos)} |",
        f"| Materiales | {_usd(k.materiales)} |",
        f"| Mano de obra | {_usd(k.mano_obra)} |",
        f"| Subtotal | {_usd(k.subtotal)} |",
        f"| IGV (18 %) | {_usd(k.igv)} |",
        f"| **Total** | **{_usd(k.total)}** |",
        "",
    ]
    if p.similares:
        lineas += ["## 4. Propuestas pasadas consultadas", "", ", ".join(p.similares), ""]
    if p.observaciones:
        lineas += ["## 5. Observaciones del validador", ""] + [f"- {o}" for o in p.observaciones] + [""]
    return "\n".join(lineas)
