# Datos

`ejemplo/` contiene datos **ficticios** para probar el asistente: un catálogo con
precios referenciales y 8 propuestas inventadas. No son cotizaciones de clientes.

Los datos reales (las más de 30 propuestas pasadas y la lista de precios
2022-2026) van en `datos/privado/`, que está excluida del repositorio por
`.gitignore`. Deben tener el mismo formato:

## `catalogo.csv`

| Columna | Uso |
|---|---|
| `codigo`, `descripcion`, `precio_usd` | Identificación y precio de venta vigente |
| `categoria` | `camara`, `nvr`, `disco`, `switch`, `ups`, `red`, `material`, `accesorio` |
| `tipo` | Cámaras: `domo`, `bala`, `bala_color`, `ptz`, `anpr`. NVR: `nvr_poe`, `nvr`. Switch: `switch_poe`. Materiales: `cable`, `kit_punto`, `gabinete`, `poste`. Otros: `enlace`, `monitor`, `ups`, `disco` |
| `mp`, `poe_w` | Cámaras: megapíxeles y consumo PoE (W) |
| `canales`, `bahias_disco` | Grabadores |
| `puertos_poe`, `presupuesto_poe_w` | Grabadores con PoE y switches |
| `capacidad_tb` | Discos |

## `propuestas.json`

Lista de propuestas pasadas anonimizadas:

```json
{
  "id": "P001",
  "fecha": "2025-03",
  "tipo_cliente": "grifo",
  "requerimiento": "Texto del pedido del cliente tal como llegó",
  "items": [{"codigo": "DS-2CD1043G2-LIU", "cantidad": 4}],
  "monto_total_usd": 1500.0
}
```

`monto_total_usd` es el monto aprobado con IGV; es la referencia del MAPE.
Los códigos de `items` deben existir en el catálogo.
