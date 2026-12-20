"""Proceso completo: requerimiento → RAG → equipos → validación → cálculos → cotización."""
from __future__ import annotations

from typing import Literal

from . import calculos as calc
from .cotizacion import Tarifas, cotizar
from .extraccion import extraer_requerimiento_reglas
from .modelos import Calculos, Producto, Propuesta, PropuestaPasada
from .recuperacion import RecuperadorTfidf
from .reglas import generar_bom_reglas, validar_y_corregir

Modo = Literal["llm", "reglas"]


class Asistente:
    def __init__(
        self,
        catalogo: dict[str, Producto],
        propuestas: list[PropuestaPasada],
        modo: Modo = "llm",
        k: int = 3,
        codec: str = "h265",
        tarifas: Tarifas | None = None,
    ):
        self.catalogo = catalogo
        self.recuperador = RecuperadorTfidf(propuestas)
        self.modo = modo
        self.k = k
        self.codec = codec
        self.tarifas = tarifas or Tarifas()

    def generar(self, texto: str, excluir: set[str] | None = None) -> Propuesta:
        # 1. Entrada: requerimiento en lenguaje natural → estructura
        if self.modo == "llm":
            from .llm import extraer_requerimiento_llm
            req = extraer_requerimiento_llm(texto)
        else:
            req = extraer_requerimiento_reglas(texto)

        # 2. Recuperación (RAG) de propuestas pasadas similares
        similares = [p for p, _ in self.recuperador.buscar(texto, self.k, excluir)]

        # 3. Lista de equipos: LLM + validación por reglas, o solo reglas (línea base)
        if self.modo == "llm":
            from .llm import generar_bom_llm
            bom = generar_bom_llm(texto, req, similares, self.catalogo)
            bom, obs = validar_y_corregir(bom, req, self.catalogo, self.codec)
        else:
            bom, obs = generar_bom_reglas(req, self.catalogo, self.codec)

        # 4. Cálculos deterministas y cotización
        mbps = calc.ancho_banda_mbps(bom, self.catalogo, self.codec)
        instalado = calc.capacidad_instalada_tb(bom, self.catalogo)
        calculos = Calculos(
            ancho_banda_mbps=round(mbps, 2),
            almacenamiento_tb=round(calc.almacenamiento_tb(mbps, req.horas_grabacion_dia, req.dias_retencion), 2),
            capacidad_instalada_tb=instalado,
            retencion_estimada_dias=round(calc.retencion_dias(instalado, mbps, req.horas_grabacion_dia), 1),
            consumo_poe_w=calc.consumo_poe_w(bom, self.catalogo),
            presupuesto_poe_w=calc.presupuesto_poe_w(bom, self.catalogo),
        )
        cot = cotizar(bom, self.catalogo, self.tarifas)

        # 5. Salida
        return Propuesta(
            requerimiento_texto=texto, requerimiento=req, similares=[s.id for s in similares],
            bom=bom, calculos=calculos, cotizacion=cot, observaciones=obs, modo=self.modo,
        )
