# Asistente LLM + RAG para propuestas técnico-económicas de videovigilancia

Proyecto de tesis de la **Maestría en Ingeniería de Sistemas e Informática, mención Inteligencia Artificial**, Universidad Nacional Mayor de San Marcos (UNMSM).

- **Autor:** Richar Quispe Curampa
- **Asesor:** Mg. Luis Antonio Bravo Roldan
- **Lugar:** Urubamba, Cusco, Perú

## Problema

En una empresa integradora de seguridad electrónica (Hikvision), cada propuesta se arma a mano: el especialista interpreta el requerimiento del cliente, elige equipos, calcula almacenamiento, ancho de banda y PoE, arma la lista de materiales (BOM) y cotiza. El proceso es lento, depende de la experiencia de pocas personas y los precios cambian cada año.

## Solución propuesta

Un asistente basado en un modelo de lenguaje (LLM) con recuperación aumentada (RAG) que, a partir del requerimiento en lenguaje natural, genera la propuesta técnico-económica completa:

1. El cliente describe su necesidad en lenguaje natural.
2. El componente **RAG** recupera información de la empresa: catálogo, fichas técnicas, más de 30 propuestas pasadas y precios 2022-2026.
3. El **LLM como agente** interpreta el pedido, selecciona equipos y redacta la propuesta.
4. **Herramientas de código y reglas** hacen los cálculos (almacenamiento, ancho de banda, PoE) y validan la compatibilidad de equipos.
5. Se entrega la propuesta completa: BOM, cálculos y cotización.

## Objetivos e hipótesis

- **Objetivo general:** desarrollar y evaluar un asistente LLM + RAG que genere propuestas técnico-económicas de videovigilancia.
- **Hipótesis general:** el asistente reduce significativamente el tiempo de elaboración de propuestas sin disminuir su exactitud.
- **Criterios de éxito (preliminares, a ajustar con el asesor):** propuestas completas en todos los casos de prueba; al menos 50 % menos de tiempo; F1 ≥ 0,85 en la lista de equipos frente al especialista; error del monto < 10 %; aceptación ≥ 4/5 (modelo TAM).
- **Metodología:** Design Science Research (DSR). Revisión de antecedentes con PRISMA 2020.

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| [`docs/Proyecto_de_tesis_UNMSM_asistente_LLM_RAG.docx`](docs/Proyecto_de_tesis_UNMSM_asistente_LLM_RAG.docx) | Proyecto de tesis (Cap. I Planteamiento, Cap. II Marco teórico, referencias), formato UNMSM |
| [`docs/Guion_exposicion_asistente_LLM_RAG.md`](docs/Guion_exposicion_asistente_LLM_RAG.md) | Guion de la exposición (6 diapositivas) |
| [`asistente_propuestas/`](asistente_propuestas/) | Código del proceso de la propuesta (prototipo) |
| [`scripts/evaluar.py`](scripts/evaluar.py) | Evaluación: F1 de la lista de equipos y MAPE del monto |
| [`datos/`](datos/) | Formato de los datos y datos de ejemplo ficticios |
| [`tests/`](tests/) | Pruebas automáticas |
| [`ejemplos/`](ejemplos/) | Propuesta de ejemplo generada por el asistente |

## Proceso de la propuesta (código)

| Paso | Qué hace | Módulo |
|---|---|---|
| 1. Entrada | Convierte el pedido en lenguaje natural en un requerimiento estructurado (zonas, cantidad y tipo de cámaras, días de grabación, postes, enlace, monitor) | `llm.py` (Claude) o `extraccion.py` (reglas) |
| 2. Recuperación (RAG) | Busca las propuestas pasadas más parecidas (TF-IDF + coseno) | `recuperacion.py` |
| 3. Lista de equipos | El LLM arma la BOM usando el catálogo y las propuestas similares | `llm.py` |
| 4. Validación por reglas | Quita códigos inexistentes y verifica canales del NVR, discos, puertos y potencia PoE, UPS y materiales | `reglas.py` |
| 5. Cálculos | Ancho de banda, almacenamiento, retención y consumo PoE con fórmulas deterministas | `calculos.py` |
| 6. Cotización | Precios del catálogo, mano de obra e IGV 18 % (nunca del LLM) | `cotizacion.py` |
| 7. Salida | Propuesta técnico-económica en Markdown y JSON | `salida.py` |

El modo `reglas` hace todo sin LLM y sirve como **línea base** para comparar con el modo `llm`.

### Instalación

```bash
python -m venv .venv && source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Para el modo `llm` se necesita acceso a la API de Claude: `ant auth login` o la variable `ANTHROPIC_API_KEY`. El modelo se cambia con `ASISTENTE_MODELO` (por defecto `claude-opus-5-5`).

### Generar una propuesta

```bash
# Sin LLM (línea base)
python -m asistente_propuestas --modo reglas "Restaurante en Pisac: 5 cámaras exteriores y 2 cámaras interiores en caja, 20 días de grabación y monitor"

# Con LLM + RAG, guardando el resultado
python -m asistente_propuestas --modo llm --archivo pedido.txt --salida propuesta.md --json propuesta.json
```

### Evaluar

Validación "dejar uno fuera": cada propuesta pasada se oculta del índice, se genera de nuevo desde su requerimiento y se compara con la del especialista.

```bash
python scripts/evaluar.py --modo reglas                       # F1 por código exacto
python scripts/evaluar.py --modo llm --nivel tipo --csv resultados/llm.csv
python scripts/evaluar.py --catalogo datos/privado/catalogo.csv --propuestas datos/privado/propuestas.json
```

Resultado de la línea base con los datos ficticios de ejemplo: F1 medio 0,848 y MAPE 6,68 % (8 propuestas).

### Pruebas

```bash
pytest -q
```

## Estado

Proyecto de tesis en etapa de planteamiento y marco teórico (seminario de investigación). El prototipo del proceso de la propuesta está en `asistente_propuestas/`; falta cargar los datos reales en `datos/privado/` y correr la evaluación con el LLM.

> Los datos de clientes, cotizaciones originales y listas de precios no se publican en este repositorio.
