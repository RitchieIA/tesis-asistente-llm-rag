"""Paso 1 sin LLM: extracción del requerimiento con reglas y expresiones regulares.

Sirve como línea base y como respaldo cuando no hay acceso a la API. Reconoce
frases como "4 cámaras interiores", "dos cámaras PTZ", "1 cámara de lectura de
placas", "grabación de 20 días", "2 postes", "enlace inalámbrico", "monitor".
"""
from __future__ import annotations

import re
import unicodedata

from .modelos import PuntoVigilancia, Requerimiento

NUMEROS = {
    "un": 1, "una": 1, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5,
    "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10, "once": 11,
    "doce": 12, "quince": 15, "dieciseis": 16, "veinte": 20,
}
_NUM = r"(\d+|" + "|".join(sorted(NUMEROS, key=len, reverse=True)) + r")"


def _plano(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def _a_int(s: str) -> int:
    return int(s) if s.isdigit() else NUMEROS[s]


def extraer_requerimiento_reglas(texto: str) -> Requerimiento:
    t = _plano(texto)
    puntos: list[PuntoVigilancia] = []
    patron = re.compile(r"\b" + _NUM + r"\s+(?:camaras?|equipos?)\b")
    coincidencias = list(patron.finditer(t))
    for n, m in enumerate(coincidencias):
        # el contexto de cada grupo llega hasta el siguiente grupo o fin de oración
        fin = coincidencias[n + 1].start() if n + 1 < len(coincidencias) else len(t)
        resto = re.split(r"[.;\n]", t[m.end():fin])[0]
        cantidad = _a_int(m.group(1))
        if resto.lstrip().startswith(":"):
            # "4 cámaras: 2 interiores y 2 exteriores" → el total se desglosa después
            continue
        if re.search(r"\bptz\b|domo motorizad|zoom", resto):
            tipo = "ptz"
        elif re.search(r"placa|anpr|lpr", resto):
            tipo = "anpr"
        else:
            tipo = "fija"
        if "exterior" in resto:
            ubicacion = "exterior"
        elif re.search(r"interior|oficina|adentro|dentro|pasillo|almacen|caja|aula|lobby|recepcion", resto):
            ubicacion = "interior"
        else:
            ubicacion = "exterior"
        mp = re.search(r"(\d+)\s*mp", resto)
        puntos.append(
            PuntoVigilancia(
                descripcion=re.split(r",| y ", m.group(0) + resto)[0].strip()[:60],
                cantidad=cantidad,
                ubicacion=ubicacion,
                tipo=tipo,
                resolucion_mp=int(mp.group(1)) if mp else None,
                color_noche=bool(re.search(r"color|colorvu", resto)),
            )
        )
    if not puntos:
        raise ValueError("No se encontró la cantidad de cámaras en el requerimiento.")

    req = Requerimiento(puntos=puntos)
    if m := re.search(r"(\d+)\s*dias", t):
        req.dias_retencion = int(m.group(1))
    if m := re.search(_NUM + r"\s+postes?", t):
        req.postes = _a_int(m.group(1))
    elif "poste" in t:
        req.postes = 1
    if m := re.search(r"(\d+)\s*(?:m|metros)\b", t):
        req.distancia_promedio_m = float(m.group(1))
    req.enlace_inalambrico = bool(re.search(r"inalambric|antena|radioenlace|puente", t))
    req.incluye_monitor = bool(re.search(r"\bmonitor(es)?\b|pantalla", t))
    req.incluye_ups = "sin ups" not in t
    return req
