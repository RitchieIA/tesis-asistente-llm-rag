# Artículo derivado de la tesis (borrador)

Borrador del artículo científico derivado de la tesis, con la estructura de la plantilla de **Frontiers** (artículo de investigación original). Está en inglés porque Frontiers solo publica en ese idioma. Revista sugerida: *Frontiers in Artificial Intelligence*; confirmar con el asesor.

**Título:** *Grounding Large Language Models in Company Knowledge, Deterministic Tools and Design Rules to Generate Video Surveillance Proposals: A Design Science Study in a Small Security Integrator*

## Archivos

| Archivo | Descripción |
|---|---|
| [`manuscript.md`](manuscript.md) | Texto fuente del artículo (Markdown). Es el archivo que se edita. |
| [`manuscript_frontiers.docx`](manuscript_frontiers.docx) | Versión Word generada con los estilos de la plantilla Frontiers. Las ecuaciones son editables en Word. |
| [`figures/figure1_architecture.tif`](figures/figure1_architecture.tif) | Figura 1 para el envío: 180 mm de ancho, 300 dpi, RGB, texto ≥ 8 pt. Frontiers pide subir las figuras por separado. También en [PNG](figures/figure1_architecture.png) y PDF. |
| [`figures/make_figure1.py`](figures/make_figure1.py) | Script que genera la Figura 1 (requiere `matplotlib`). |

## Normas de Frontiers aplicadas

- Autores con afiliación numerada, autor de correspondencia con asterisco y correo.
- Número de palabras, figuras y tablas en la primera página (actualizar el número de palabras al terminar).
- Resumen en un solo párrafo, estructurado (Introduction, Methods, Results, Discussion), sin citas y con menos de 350 palabras.
- Entre 5 y 8 palabras clave (hay 8).
- Introducción sin subtítulos; secciones Materials and methods, Results y Discussion.
- Declaración de ética dentro de Materials and methods (hay estudio con personas).
- Inglés estadounidense y citas autor-año (Harvard).
- Ecuaciones editables; tablas al final en formato editable; leyendas de figuras al final; figura aparte en TIFF.
- Declaraciones: Conflict of Interest, Author Contributions (con iniciales, taxonomía CRediT), Funding, Acknowledgments, Generative AI Statement, Supplementary Material y Data Availability Statement.

## Estado

Las secciones de introducción, trabajos relacionados, métodos, discusión (puntos a tratar), limitaciones y referencias están redactadas a partir del proyecto de tesis. **No hay resultados**: todavía falta medir la línea base del proceso manual y correr el experimento. Todo lo que falta está marcado en el texto como `[PENDING: ...]`; no se inventó ningún dato.

Por confidencialidad, el artículo no incluye nombres de clientes, montos de propuestas ni precios de proveedores. Solo se cita una proporción (la cámara ANPR que representaba el 41 % de un proyecto).

## Pendientes principales

1. Revisar con el asesor el texto, el orden de autores y la revista elegida.
2. Medir la línea base del proceso manual (propuestas por mes, horas por propuesta, porcentaje con correcciones, tasa de conversión).
3. Fijar los umbrales de éxito con el asesor (Tabla 3).
4. Completar los datos de implementación: LLM y versión, modelo de embeddings, base vectorial, tamaño de fragmentos y *top-k*, commit del código usado.
5. Definir el número de casos de prueba, de participantes y de repeticiones, y el segundo evaluador.
6. Confirmar cómo se aplican el margen y la mano de obra (Ecuación 3).
7. Correr el experimento y redactar Resultados, Discusión y Conclusión; completar la Tabla 4 y el resumen.
8. Revisar la declaración de uso de IA generativa (se usó Claude para redactar el borrador y la figura).
9. Declarar la relación del autor con la empresa (conflicto de interés) y el financiamiento.
10. Consultar si la universidad exige aprobación de un comité de ética para el estudio con usuarios.

## Regenerar el Word y la figura

```bash
# Figura 1
python paper/figures/make_figure1.py

# Word con los estilos de Frontiers (la plantilla se descarga de la página de Frontiers)
pandoc paper/manuscript.md -o paper/manuscript_frontiers.docx --reference-doc=frontiers_template.docx
```
