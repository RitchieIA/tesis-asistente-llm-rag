"""Estructuras de datos del proceso de la propuesta."""
from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field

Ubicacion = Literal["interior", "exterior"]
TipoCamara = Literal["fija", "ptz", "anpr"]


class PuntoVigilancia(BaseModel):
    """Grupo de cámaras con el mismo propósito (p. ej. "4 cámaras en el patio")."""

    descripcion: str = Field(description="Zona o propósito, p. ej. 'ingreso principal'")
    cantidad: int = Field(ge=1)
    ubicacion: Ubicacion = "exterior"
    tipo: TipoCamara = "fija"
    resolucion_mp: Optional[int] = Field(
        default=None, description="Megapíxeles pedidos por el cliente; vacío si no lo dijo"
    )
    color_noche: bool = Field(default=False, description="Pide imagen a color de noche (ColorVu)")


class Requerimiento(BaseModel):
    """Requerimiento del cliente ya estructurado (salida del paso 1)."""

    puntos: list[PuntoVigilancia]
    dias_retencion: int = Field(default=30, ge=1)
    horas_grabacion_dia: int = Field(default=24, ge=1, le=24)
    distancia_promedio_m: float = Field(
        default=30, description="Metros de cable promedio de cada cámara al grabador"
    )
    postes: int = Field(default=0, ge=0)
    enlace_inalambrico: bool = False
    incluye_monitor: bool = False
    incluye_ups: bool = True
    notas: str = ""

    @property
    def total_camaras(self) -> int:
        return sum(p.cantidad for p in self.puntos)


class Producto(BaseModel):
    """Fila del catálogo con precio vigente."""

    codigo: str
    descripcion: str
    categoria: str
    tipo: str
    mp: Optional[int] = None
    canales: Optional[int] = None
    bahias_disco: Optional[int] = None
    puertos_poe: Optional[int] = None
    presupuesto_poe_w: Optional[float] = None
    poe_w: Optional[float] = None
    capacidad_tb: Optional[float] = None
    precio_usd: float


class ItemBOM(BaseModel):
    """Ítem de la lista de materiales."""

    codigo: str
    cantidad: int = Field(ge=1)
    justificacion: str = ""


class PropuestaPasada(BaseModel):
    """Propuesta histórica de la empresa (base de conocimiento del RAG)."""

    id: str
    fecha: str
    tipo_cliente: str
    requerimiento: str
    items: list[ItemBOM]
    monto_total_usd: float = Field(description="Monto aprobado, con IGV")


class LineaCotizacion(BaseModel):
    codigo: str
    descripcion: str
    categoria: str
    cantidad: int
    precio_unit: float
    subtotal: float


class Cotizacion(BaseModel):
    lineas: list[LineaCotizacion]
    equipos: float
    materiales: float
    mano_obra: float
    subtotal: float
    igv: float
    total: float
    moneda: str = "USD"


class Calculos(BaseModel):
    ancho_banda_mbps: float
    almacenamiento_tb: float
    capacidad_instalada_tb: float
    retencion_estimada_dias: float
    consumo_poe_w: float
    presupuesto_poe_w: float


class Propuesta(BaseModel):
    """Salida completa del asistente."""

    requerimiento_texto: str
    requerimiento: Requerimiento
    similares: list[str] = Field(description="Id de las propuestas pasadas recuperadas")
    bom: list[ItemBOM]
    calculos: Calculos
    cotizacion: Cotizacion
    observaciones: list[str] = []
    modo: str = "reglas"
