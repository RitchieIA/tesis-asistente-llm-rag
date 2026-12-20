# Artículo derivado de la tesis (borrador)

Borrador del artículo científico derivado de la tesis, con la estructura de la plantilla de **Frontiers** (artículo de investigación original). Está en inglés porque Frontiers solo publica en ese idioma. Revista sugerida: *Frontiers in Artificial Intelligence*; confirmar con el asesor.

**Título:** *Grounding Large Language Models in Company Knowledge, Deterministic Tools and Design Rules to Generate Video Surveillance Proposals: A Design Science Study in a Small Security Integrator*

## Archivos

| Archivo | Descripción |
|---|---|
| [`manuscript.md`](manuscript.md) | Texto fuente del artículo (Markdown). Es el archivo que se edita. |
| [`manuscript_frontiers.docx`](manuscript_frontiers.docx) | Versión Word generada con los estilos de la plantilla Frontiers. Las ecuaciones son editables en Word. |
| [`figures/figure1_architecture.png`](figures/figure1_architecture.png) | Figura 1: arquitectura del asistente (también en PDF). Frontiers pide subir las figuras por separado. |
| [`figures/make_figure1.py`](figures/make_figure1.py) | Script que genera la Figura 1 (requiere `matplotlib`). |

## Estado

Las secciones de introducción, trabajos relacionados, métodos, discusión (puntos a tratar), limitaciones y referencias están redactadas a partir del proyecto de tesis. **No hay resultados**: todavía falta medir la línea base del proceso manual y correr el experimento. Todo lo que falta está marcado en el texto como `[PENDING: ...]`; no se inventó ningún dato.

Por confidencialidad, el artículo no incluye nombres de clientes, montos de propuestas ni precios de proveedores. Solo se cita una proporción (la cámara ANPR que representaba el 41 % de un proyecto).

## Pendientes principales

1. Confirmar con el asesor si figura como coautor, el orden de autores y el correo institucional.
2. Medir la línea base del proceso manual (propuestas por mes, horas por propuesta, porcentaje con correcciones, tasa de conversión).
3. Fijar los umbrales de éxito con el asesor (Tabla 3).
4. Completar los datos de implementación: LLM y versión, modelo de embeddings, base vectorial, tamaño de fragmentos y *top-k*, commit del código usado.
5. Definir el número de casos de prueba, de participantes y de repeticiones, y el segundo evaluador.
6. Confirmar cómo se aplican el margen y la mano de obra (Ecuación 3).
7. Correr el experimento y redactar Resultados, Discusión y Conclusión; completar la Tabla 4 y el resumen.
8. Verificar los identificadores de Lin et al. (2025), Liu y Du (2026) y Valerio et al. (2026).
9. Declarar la relación del autor con la empresa (conflicto de interés) y el financiamiento.
10. Consultar si la universidad exige aprobación de un comité de ética para el estudio con usuarios.

## Regenerar el Word y la figura

```bash
# Figura 1
python paper/figures/make_figure1.py

# Word con los estilos de Frontiers (la plantilla se descarga de la página de Frontiers)
pandoc paper/manuscript.md -o paper/manuscript_frontiers.docx --reference-doc=frontiers_template.docx
```
