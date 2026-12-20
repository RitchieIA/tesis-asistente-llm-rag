"""Uso: python -m asistente_propuestas "texto del requerimiento" [--modo reglas]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .datos import DATOS_EJEMPLO, cargar_catalogo, cargar_propuestas
from .pipeline import Asistente
from .salida import propuesta_markdown


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Genera una propuesta técnico-económica de videovigilancia.")
    ap.add_argument("requerimiento", nargs="?", help="Texto del cliente; si se omite se lee de --archivo o stdin")
    ap.add_argument("--archivo", type=Path, help="Archivo de texto con el requerimiento")
    ap.add_argument("--modo", choices=["llm", "reglas"], default="llm")
    ap.add_argument("--catalogo", type=Path, default=DATOS_EJEMPLO / "catalogo.csv")
    ap.add_argument("--propuestas", type=Path, default=DATOS_EJEMPLO / "propuestas.json")
    ap.add_argument("--salida", type=Path, help="Guardar la propuesta en Markdown")
    ap.add_argument("--json", type=Path, help="Guardar la propuesta completa en JSON")
    a = ap.parse_args(argv)

    if a.requerimiento:
        texto = a.requerimiento
    elif a.archivo:
        texto = a.archivo.read_text(encoding="utf-8")
    else:
        texto = sys.stdin.read()

    asistente = Asistente(cargar_catalogo(a.catalogo), cargar_propuestas(a.propuestas), modo=a.modo)
    propuesta = asistente.generar(texto)
    md = propuesta_markdown(propuesta)
    if a.salida:
        a.salida.write_text(md, encoding="utf-8")
    if a.json:
        a.json.write_text(propuesta.model_dump_json(indent=2), encoding="utf-8")
    if not a.salida:
        print(md)
    return 0
