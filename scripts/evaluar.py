"""Evaluación del asistente con validación cruzada "dejar uno fuera".

Para cada propuesta pasada se oculta esa propuesta del índice RAG, se genera una
nueva a partir de su requerimiento y se compara con lo que hizo el especialista:
  - F1 de la lista de equipos (HE2: F1 ≥ 0,85)
  - Error del monto cotizado (HE3: MAPE < 10 %)
  - Tiempo de generación por propuesta (insumo para HE1)

Ejemplos:
  python scripts/evaluar.py --modo reglas
  python scripts/evaluar.py --modo llm --nivel tipo --csv resultados/llm.csv
  python scripts/evaluar.py --propuestas datos/privado/propuestas.json --catalogo datos/privado/catalogo.csv
"""
from __future__ import annotations

import argparse
import csv
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from asistente_propuestas.datos import DATOS_EJEMPLO, cargar_catalogo, cargar_propuestas  # noqa: E402
from asistente_propuestas.metricas import error_porcentual, mape, prf_items  # noqa: E402
from asistente_propuestas.pipeline import Asistente  # noqa: E402

UMBRAL_F1 = 0.85
UMBRAL_MAPE = 10.0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modo", choices=["llm", "reglas"], default="reglas")
    ap.add_argument("--nivel", choices=["codigo", "tipo"], default="codigo",
                    help="Comparar ítems por código exacto o por categoría/tipo de equipo")
    ap.add_argument("--con-cantidad", action="store_true", help="F1 ponderado por cantidades")
    ap.add_argument("--catalogo", type=Path, default=DATOS_EJEMPLO / "catalogo.csv")
    ap.add_argument("--propuestas", type=Path, default=DATOS_EJEMPLO / "propuestas.json")
    ap.add_argument("--k", type=int, default=3, help="Propuestas similares a recuperar")
    ap.add_argument("--csv", type=Path, help="Guardar el resultado por propuesta")
    a = ap.parse_args(argv)

    catalogo = cargar_catalogo(a.catalogo)
    propuestas = cargar_propuestas(a.propuestas)
    asistente = Asistente(catalogo, propuestas, modo=a.modo, k=a.k)

    filas = []
    for prop in propuestas:
        t0 = time.perf_counter()
        try:
            gen = asistente.generar(prop.requerimiento, excluir={prop.id})
        except Exception as e:  # se registra el caso fallido y se sigue
            print(f"{prop.id}: error {type(e).__name__}: {e}", file=sys.stderr)
            filas.append({"id": prop.id, "completa": 0})
            continue
        seg = time.perf_counter() - t0
        m = prf_items(gen.bom, prop.items, a.nivel, a.con_cantidad, catalogo)
        filas.append({
            "id": prop.id,
            "completa": 1,
            "precision": round(m.precision, 3),
            "exhaustividad": round(m.exhaustividad, 3),
            "f1": round(m.f1, 3),
            "monto_real": prop.monto_total_usd,
            "monto_generado": gen.cotizacion.total,
            "error_pct": round(error_porcentual(prop.monto_total_usd, gen.cotizacion.total), 2),
            "segundos": round(seg, 2),
            "similares": " ".join(gen.similares),
        })

    ok = [f for f in filas if f["completa"]]
    print(f"Modo: {a.modo} | comparación por {a.nivel}{' con cantidades' if a.con_cantidad else ''}")
    print(f"{'id':<6}{'P':>7}{'R':>7}{'F1':>7}{'real':>12}{'generado':>12}{'error %':>9}")
    for f in ok:
        print(f"{f['id']:<6}{f['precision']:>7.2f}{f['exhaustividad']:>7.2f}{f['f1']:>7.2f}"
              f"{f['monto_real']:>12,.2f}{f['monto_generado']:>12,.2f}{f['error_pct']:>9.1f}")
    if not ok:
        print("Ninguna propuesta se generó.")
        return 1

    f1_medio = statistics.mean(f["f1"] for f in ok)
    error_medio = mape([f["monto_real"] for f in ok], [f["monto_generado"] for f in ok])
    print()
    print(f"Propuestas completas: {len(ok)}/{len(filas)}")
    print(f"F1 medio de equipos:  {f1_medio:.3f}  (criterio ≥ {UMBRAL_F1}: {'cumple' if f1_medio >= UMBRAL_F1 else 'no cumple'})")
    print(f"MAPE del monto:       {error_medio:.2f} %  (criterio < {UMBRAL_MAPE} %: {'cumple' if error_medio < UMBRAL_MAPE else 'no cumple'})")
    print(f"Tiempo medio:         {statistics.mean(f['segundos'] for f in ok):.2f} s por propuesta")

    if a.csv:
        a.csv.parent.mkdir(parents=True, exist_ok=True)
        campos = list(ok[0].keys())
        with open(a.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=campos, extrasaction="ignore")
            w.writeheader()
            w.writerows(filas)
        print(f"Resultados guardados en {a.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
