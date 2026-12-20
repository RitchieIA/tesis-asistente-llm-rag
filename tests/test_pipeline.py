import json

import httpx2 as httpx
import pytest

from asistente_propuestas import calculos, llm
from asistente_propuestas.datos import cargar_catalogo, cargar_propuestas
from asistente_propuestas.extraccion import extraer_requerimiento_reglas
from asistente_propuestas.metricas import mape, prf_items
from asistente_propuestas.modelos import ItemBOM, PuntoVigilancia, Requerimiento
from asistente_propuestas.pipeline import Asistente
from asistente_propuestas.reglas import validar_y_corregir
from asistente_propuestas.salida import propuesta_markdown

CAT = cargar_catalogo()
PROPS = cargar_propuestas()


def test_almacenamiento_formula():
    # 10 Mbps durante 24 h y 30 días = 3,24 TB
    assert calculos.almacenamiento_tb(10, 24, 30) == pytest.approx(3.24)


def test_extraccion_reglas_desglose():
    r = extraer_requerimiento_reglas(
        "Necesito 4 cámaras: 2 cámaras interiores en oficina y 2 cámaras exteriores. "
        "Una cámara PTZ en el patio. Grabación de 20 días, 2 postes y monitor."
    )
    assert [(p.cantidad, p.ubicacion, p.tipo) for p in r.puntos] == [
        (2, "interior", "fija"), (2, "exterior", "fija"), (1, "exterior", "ptz")]
    assert (r.dias_retencion, r.postes, r.incluye_monitor) == (20, 2, True)


def test_validador_quita_alucinaciones_y_completa():
    req = Requerimiento(puntos=[PuntoVigilancia(descripcion="patio", cantidad=10)], dias_retencion=30)
    bom = [ItemBOM(codigo="DS-2CD1043G2-LIU", cantidad=10), ItemBOM(codigo="DS-XXXX-INVENTADO", cantidad=1),
           ItemBOM(codigo="DS-7604NXI-K1-4P", cantidad=1)]
    bom, obs = validar_y_corregir(bom, req, CAT)
    codigos = {i.codigo for i in bom}
    assert "DS-XXXX-INVENTADO" not in codigos
    canales = sum((CAT[i.codigo].canales or 0) * i.cantidad for i in bom)
    assert canales >= 10
    mbps = calculos.ancho_banda_mbps(bom, CAT)
    assert calculos.capacidad_instalada_tb(bom, CAT) >= calculos.almacenamiento_tb(mbps, 24, 30) * 0.95
    assert calculos.presupuesto_poe_w(bom, CAT) >= calculos.consumo_poe_w(bom, CAT)
    assert any("inventado" in o.lower() for o in obs)


def test_metricas():
    gen = [ItemBOM(codigo="A", cantidad=1), ItemBOM(codigo="B", cantidad=1)]
    ref = [ItemBOM(codigo="A", cantidad=1), ItemBOM(codigo="C", cantidad=1)]
    m = prf_items(gen, ref)
    assert (m.precision, m.exhaustividad, m.f1) == (0.5, 0.5, 0.5)
    assert mape([100, 200], [110, 180]) == pytest.approx(10.0)


def test_recuperacion_encuentra_mismo_tipo():
    a = Asistente(CAT, PROPS, modo="reglas")
    top = a.recuperador.buscar("grifo con lectura de placas e islas de despacho", k=1)
    assert top[0][0].tipo_cliente == "grifo"


def test_pipeline_reglas_genera_propuesta():
    a = Asistente(CAT, PROPS, modo="reglas")
    p = a.generar("Hotel con 6 cámaras interiores y 2 cámaras exteriores, 15 días de grabación")
    assert p.cotizacion.total > 0
    assert p.cotizacion.igv == pytest.approx(p.cotizacion.subtotal * 0.18, abs=0.01)
    assert "Total" in propuesta_markdown(p)


def _respuesta(texto: str) -> dict:
    return {
        "id": "msg_prueba", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
        "content": [{"type": "text", "text": texto}], "stop_reason": "end_turn", "stop_sequence": None,
        "usage": {"input_tokens": 10, "output_tokens": 10},
    }


def test_pipeline_llm_con_api_simulada(monkeypatch):
    import anthropic

    req = {"puntos": [{"descripcion": "patio", "cantidad": 3, "ubicacion": "exterior", "tipo": "fija",
                       "resolucion_mp": 4, "color_noche": False}],
           "dias_retencion": 15, "horas_grabacion_dia": 24, "distancia_promedio_m": 30, "postes": 0,
           "enlace_inalambrico": False, "incluye_monitor": False, "incluye_ups": True, "notas": ""}
    bom = {"items": [{"codigo": "DS-2CD1043G2-LIU", "cantidad": 3, "justificacion": "patio"},
                     {"codigo": "DS-7604NXI-K1-4P", "cantidad": 1, "justificacion": "grabador"}]}
    respuestas = iter([json.dumps(req), json.dumps(bom)])
    enviados = []

    def manejar(request: httpx.Request):
        enviados.append(json.loads(request.content))
        return httpx.Response(200, json=_respuesta(next(respuestas)))

    cliente = anthropic.Anthropic(api_key="prueba", http_client=httpx.Client(transport=httpx.MockTransport(manejar)))
    monkeypatch.setattr(llm, "_cliente", lambda: cliente)

    p = Asistente(CAT, PROPS, modo="llm").generar("3 cámaras exteriores en el patio, 15 días")
    assert enviados[0]["model"] == llm.MODELO
    assert enviados[0]["fallbacks"] == "default"
    assert "output_config" in enviados[1] and "<catalogo>" in enviados[1]["messages"][0]["content"]
    codigos = {i.codigo for i in p.bom}
    assert {"DS-2CD1043G2-LIU", "DS-7604NXI-K1-4P"} <= codigos and p.modo == "llm"
