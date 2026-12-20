"""Reglas de diseño y validación (componente simbólico del asistente).

- ``elegir_camara`` y ``generar_bom_reglas`` forman la línea base sin LLM.
- ``validar_y_corregir`` se aplica a cualquier lista de equipos (la del LLM o la
  de la línea base): quita códigos que no existen en el catálogo (alucinaciones)
  y verifica canales del NVR, capacidad de discos, puertos y presupuesto PoE,
  UPS y materiales. Cada corrección queda registrada como observación.
"""
from __future__ import annotations

import math
from collections import OrderedDict

from . import calculos as calc
from .modelos import ItemBOM, Producto, PuntoVigilancia, Requerimiento

METROS_POR_CAJA_CABLE = 305
DISTANCIA_MAX_POE_M = 90


def _por_tipo(catalogo: dict[str, Producto], categoria: str, tipo: str | None = None) -> list[Producto]:
    return [p for p in catalogo.values() if p.categoria == categoria and (tipo is None or p.tipo == tipo)]


def _primero(catalogo, categoria, tipo) -> Producto:
    candidatos = _por_tipo(catalogo, categoria, tipo)
    if not candidatos:
        raise ValueError(f"El catálogo no tiene productos de tipo {categoria}/{tipo}")
    return min(candidatos, key=lambda p: p.precio_usd)


# ----------------------------------------------------------------- selección
def elegir_camara(punto: PuntoVigilancia, catalogo: dict[str, Producto]) -> Producto:
    if punto.tipo in ("ptz", "anpr"):
        return _primero(catalogo, "camara", punto.tipo)
    mp = punto.resolucion_mp or 4
    if punto.color_noche or mp >= 8:
        tipo = "bala_color"
    else:
        tipo = "domo" if punto.ubicacion == "interior" else "bala"
    candidatos = sorted(_por_tipo(catalogo, "camara", tipo), key=lambda p: (p.mp or 0, p.precio_usd))
    for p in candidatos:
        if (p.mp or 0) >= mp:
            return p
    return candidatos[-1]


def elegir_nvr(n_camaras: int, distancia_m: float, catalogo) -> tuple[Producto, int]:
    poe = sorted(_por_tipo(catalogo, "nvr", "nvr_poe"), key=lambda p: p.canales or 0)
    normales = sorted(_por_tipo(catalogo, "nvr", "nvr"), key=lambda p: p.canales or 0)
    if distancia_m <= DISTANCIA_MAX_POE_M:
        for p in poe:
            if (p.canales or 0) >= n_camaras:
                return p, 1
    for p in normales:
        if (p.canales or 0) >= n_camaras:
            return p, 1
    mayor = normales[-1]
    return mayor, math.ceil(n_camaras / (mayor.canales or 1))


def elegir_discos(necesario_tb: float, bahias: int, catalogo) -> tuple[Producto, int]:
    """Combinación más barata de discos iguales que cubre lo necesario y cabe en las bahías."""
    discos = sorted(_por_tipo(catalogo, "disco"), key=lambda p: p.capacidad_tb or 0)
    opciones = []
    for d in discos:
        k = max(1, math.ceil(necesario_tb / (d.capacidad_tb or 1)))
        if k <= bahias:
            opciones.append((k * d.precio_usd, -(d.capacidad_tb or 0), d, k))
    if opciones:
        _, _, d, k = min(opciones, key=lambda o: (o[0], o[1]))
        return d, k
    return discos[-1], max(1, bahias)


def elegir_switch(puertos: int, watts: float, catalogo) -> list[tuple[Producto, int]]:
    switches = sorted(_por_tipo(catalogo, "switch"), key=lambda p: p.puertos_poe or 0)
    for s in switches:
        if (s.puertos_poe or 0) >= puertos and (s.presupuesto_poe_w or 0) >= watts:
            return [(s, 1)]
    mayor = switches[-1]
    k = max(math.ceil(puertos / (mayor.puertos_poe or 1)), math.ceil(watts / (mayor.presupuesto_poe_w or 1)))
    return [(mayor, k)]


# ----------------------------------------------------------------- utilidades
def fusionar(bom: list[ItemBOM]) -> list[ItemBOM]:
    unidos: OrderedDict[str, ItemBOM] = OrderedDict()
    for i in bom:
        if i.codigo in unidos:
            unidos[i.codigo].cantidad += i.cantidad
        else:
            unidos[i.codigo] = i.model_copy()
    return list(unidos.values())


def _de_categoria(bom, catalogo, categoria, tipo=None):
    return [
        i for i in bom
        if catalogo[i.codigo].categoria == categoria and (tipo is None or catalogo[i.codigo].tipo == tipo)
    ]


def _quitar(bom, items):
    codigos = {i.codigo for i in items}
    return [i for i in bom if i.codigo not in codigos]


# ----------------------------------------------------------------- validación
def validar_y_corregir(
    bom: list[ItemBOM], req: Requerimiento, catalogo: dict[str, Producto], codec: str = "h265"
) -> tuple[list[ItemBOM], list[str]]:
    obs: list[str] = []

    desconocidos = [i.codigo for i in bom if i.codigo not in catalogo]
    if desconocidos:
        obs.append(f"Se quitaron códigos que no existen en el catálogo: {', '.join(desconocidos)}")
    bom = fusionar([i for i in bom if i.codigo in catalogo])

    # Cámaras
    camaras = _de_categoria(bom, catalogo, "camara")
    n = sum(i.cantidad for i in camaras)
    if n != req.total_camaras:
        obs.append(
            f"La lista tenía {n} cámaras y el requerimiento pide {req.total_camaras}; "
            "se reemplazaron por la selección por reglas."
        )
        bom = _quitar(bom, camaras)
        bom = fusionar(bom + bom_camaras(req, catalogo))
        n = req.total_camaras

    # Grabador
    nvrs = _de_categoria(bom, catalogo, "nvr")
    canales = sum((catalogo[i.codigo].canales or 0) * i.cantidad for i in nvrs)
    if canales < n:
        nvr, k = elegir_nvr(n, req.distancia_promedio_m, catalogo)
        if canales:
            obs.append(f"Grabador sin canales suficientes ({canales} < {n}); se cambia por {k} × {nvr.codigo}.")
        else:
            obs.append(f"Se selecciona {k} × {nvr.codigo} ({nvr.canales} canales) para {n} cámaras.")
        bom = _quitar(bom, nvrs) + [ItemBOM(codigo=nvr.codigo, cantidad=k, justificacion=f"{nvr.canales} canales")]
        nvrs = _de_categoria(bom, catalogo, "nvr")
    bahias = sum((catalogo[i.codigo].bahias_disco or 0) * i.cantidad for i in nvrs)

    # Discos
    mbps = calc.ancho_banda_mbps(bom, catalogo, codec)
    necesario = calc.almacenamiento_tb(mbps, req.horas_grabacion_dia, req.dias_retencion)
    discos = _de_categoria(bom, catalogo, "disco")
    instalado = calc.capacidad_instalada_tb(bom, catalogo)
    n_discos = sum(i.cantidad for i in discos)
    if instalado < necesario * 0.95 or n_discos > bahias or n_discos == 0:
        d, k = elegir_discos(necesario, bahias, catalogo)
        obs.append(
            f"Almacenamiento: se requieren {necesario:.1f} TB para {req.dias_retencion} días; "
            f"se usa {k} × {d.codigo}."
        )
        bom = _quitar(bom, discos) + [
            ItemBOM(codigo=d.codigo, cantidad=k, justificacion=f"{necesario:.1f} TB requeridos")
        ]
        if k * (d.capacidad_tb or 0) < necesario:
            dias = calc.retencion_dias(k * (d.capacidad_tb or 0), mbps, req.horas_grabacion_dia)
            obs.append(f"Con las bahías disponibles la retención alcanzable es de {dias:.0f} días.")

    # PoE: puertos y potencia
    consumo = calc.consumo_poe_w(bom, catalogo)
    puertos = sum(
        (catalogo[i.codigo].puertos_poe or 0) * i.cantidad
        for i in bom
        if catalogo[i.codigo].categoria in ("nvr", "switch")
    )
    presupuesto = calc.presupuesto_poe_w(bom, catalogo)
    if puertos < n or presupuesto < consumo:
        faltan_p = max(0, n - puertos)
        faltan_w = max(0.0, consumo - presupuesto)
        if faltan_p == 0:
            faltan_p = 1
        for s, k in elegir_switch(faltan_p, faltan_w, catalogo):
            bom.append(ItemBOM(codigo=s.codigo, cantidad=k, justificacion="puertos/potencia PoE"))
        obs.append(
            f"PoE insuficiente (puertos {puertos}/{n}, potencia {presupuesto:.0f}/{consumo:.0f} W); "
            "se agrega switch PoE."
        )

    # Energía, materiales y accesorios
    if req.incluye_ups and not _de_categoria(bom, catalogo, "ups"):
        ups = "UPS-1KVA" if n <= 8 else "UPS-2KVA"
        if ups in catalogo:
            bom.append(ItemBOM(codigo=ups, cantidad=1, justificacion="respaldo eléctrico"))
    _asegurar(bom, catalogo, "material", "cable",
              math.ceil(n * req.distancia_promedio_m / METROS_POR_CAJA_CABLE), "metrado de cable")
    _asegurar(bom, catalogo, "material", "kit_punto", n, "un kit por punto")
    if n > 4:
        _asegurar(bom, catalogo, "material", "gabinete", 1, "ordenar grabador y switch")
    if req.postes:
        _asegurar(bom, catalogo, "material", "poste", req.postes, "pedido del cliente")
    if req.enlace_inalambrico:
        _asegurar(bom, catalogo, "red", "enlace", 1, "punto alejado sin cable")
    if req.incluye_monitor:
        _asegurar(bom, catalogo, "accesorio", "monitor", 1, "visualización local")
    return fusionar(bom), obs


def _asegurar(bom, catalogo, categoria, tipo, cantidad, motivo):
    if cantidad <= 0 or _de_categoria(bom, catalogo, categoria, tipo):
        return
    candidatos = _por_tipo(catalogo, categoria, tipo)
    if candidatos:
        bom.append(ItemBOM(codigo=candidatos[0].codigo, cantidad=cantidad, justificacion=motivo))


# ----------------------------------------------------------------- línea base
def bom_camaras(req: Requerimiento, catalogo) -> list[ItemBOM]:
    return [
        ItemBOM(codigo=elegir_camara(p, catalogo).codigo, cantidad=p.cantidad, justificacion=p.descripcion)
        for p in req.puntos
    ]


def generar_bom_reglas(req: Requerimiento, catalogo, codec: str = "h265"):
    """Línea base sin LLM: cámaras por reglas y el resto lo completa la validación."""
    return validar_y_corregir(bom_camaras(req, catalogo), req, catalogo, codec)
