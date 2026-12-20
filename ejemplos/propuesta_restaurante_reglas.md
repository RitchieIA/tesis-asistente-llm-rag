# Propuesta técnico-económica de videovigilancia

**Empresa:** Qosqo Tech  
**Fecha:** 2026-12-20  
**Generada por:** asistente LLM + RAG (modo reglas)

## 1. Requerimiento del cliente

> Restaurante en Pisac: 5 cámaras exteriores y 2 cámaras interiores en caja, 20 días de grabación y monitor

| Zona | Cant. | Ubicación | Tipo | MP | Color noche |
|---|---:|---|---|---:|---|
| 5 camaras exteriores | 5 | exterior | fija | - | no |
| 2 camaras interiores en caja | 2 | interior | fija | - | no |

Grabación 24 h/día, retención pedida 20 días.

## 2. Cálculos de diseño

- Ancho de banda hacia el grabador: **17.5 Mbps**
- Almacenamiento requerido: **3.78 TB**; instalado: 4 TB (retención estimada 21 días)
- Consumo PoE de cámaras: **49 W** de 80 W disponibles

## 3. Lista de equipos, materiales y cotización

| Código | Descripción | Cant. | P. unit. | Subtotal |
|---|---|---:|---:|---:|
| DS-2CD1043G2-LIU | Cámara IP bala 4 MP Smart Hybrid Light 4 mm IP67 | 5 | 75.00 | 375.00 |
| DS-2CD1143G2-LIU | Cámara IP domo 4 MP Smart Hybrid Light 2.8 mm | 2 | 75.00 | 150.00 |
| DS-7608NXI-K2-8P | NVR 8 canales 8 puertos PoE 2 bahías | 1 | 230.00 | 230.00 |
| WD43PURZ | Disco duro WD Purple 4 TB videovigilancia | 1 | 110.00 | 110.00 |
| UPS-1KVA | UPS interactivo 1 kVA | 1 | 110.00 | 110.00 |
| CABLE-UTP6-EXT | Cable UTP Cat6 exterior caja 305 m | 1 | 120.00 | 120.00 |
| KIT-PUNTO | Kit por punto: caja de paso + conectores RJ45 + tubería | 7 | 12.00 | 84.00 |
| GAB-9U | Gabinete de pared 9U con bandeja | 1 | 110.00 | 110.00 |
| MON-24 | Monitor 24 pulgadas Full HD | 1 | 130.00 | 130.00 |

| Concepto | Monto |
|---|---:|
| Equipos | USD 975.00 |
| Materiales | USD 444.00 |
| Mano de obra | USD 305.00 |
| Subtotal | USD 1,724.00 |
| IGV (18 %) | USD 310.32 |
| **Total** | **USD 2,034.32** |

## 4. Propuestas pasadas consultadas

E01, E02, E08

## 5. Observaciones del validador

- Se selecciona 1 × DS-7608NXI-K2-8P (8 canales) para 7 cámaras.
- Almacenamiento: se requieren 3.8 TB para 20 días; se usa 1 × WD43PURZ.
