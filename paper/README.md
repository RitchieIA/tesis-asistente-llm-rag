# Artículo derivado de la tesis (borrador)

Borrador del artículo científico derivado de la tesis, en **formato estándar de artículo científico en español**: estructura IMRyD y normas APA 7. Es el formato que aceptan la mayoría de revistas de ingeniería en América Latina (indexadas en Latindex, SciELO o Scopus) y coincide con la norma APA que exige la UNMSM. Cuando se elija la revista, solo habrá que ajustar detalles de su plantilla (márgenes, extensión, formato de autores).

**Título:** Asistente basado en modelos de lenguaje de gran escala, recuperación de conocimiento y reglas de diseño para generar propuestas técnico-económicas de videovigilancia en una pequeña empresa integradora del Cusco.

**Autores:** Richar Quispe Curampa (autor de correspondencia, richar.quispec@unmsm.edu.pe) y Mg. Luis Antonio Bravo Roldan, Unidad de Posgrado, FISI, UNMSM.

## Archivos

| Archivo | Descripción |
|---|---|
| [`articulo.md`](articulo.md) | Texto fuente del artículo (Markdown). Es el archivo que se edita. |
| [`articulo.docx`](articulo.docx) | Versión Word lista para revisar. Las ecuaciones son editables en Word. |
| [`figures/figura1_arquitectura.png`](figures/figura1_arquitectura.png) | Figura 1: arquitectura del asistente (300 dpi; también en PDF). |
| [`figures/make_figure1.py`](figures/make_figure1.py) | Script que genera la Figura 1 (requiere `matplotlib`). |
| [`build_docx.py`](build_docx.py) | Script que genera el Word con el formato (requiere `pandoc` y `python-docx`). |

## Formato

- Hoja A4, márgenes de 2,5 cm, Times New Roman 12, interlineado 1,5 y texto justificado.
- Título en español y en inglés, autores con afiliación y autor de correspondencia.
- Resumen y abstract de unas 250 palabras, con palabras clave y keywords.
- Secciones: 1. Introducción, 2. Trabajos relacionados, 3. Metodología, 4. Resultados, 5. Discusión, 6. Conclusiones, Declaraciones y Referencias.
- Tablas y figuras dentro del texto, según APA 7: número en negrita, título en cursiva encima y nota debajo.
- Citas autor-año y referencias APA 7 con DOI y sangría francesa.
- Declaraciones de conflicto de intereses, contribución de autores, financiamiento, uso de IA generativa y disponibilidad de datos, que hoy piden casi todas las revistas.

## Estado

La introducción, los trabajos relacionados, la metodología, la discusión (puntos a tratar), las limitaciones y las referencias están redactados a partir del proyecto de tesis. **No hay resultados**: falta medir la línea base del proceso manual y correr el experimento. Todo lo que falta está marcado como `[PENDIENTE: ...]` y no se inventó ningún dato. Por confidencialidad, no se incluyen nombres de clientes, montos de propuestas ni precios de proveedores.

## Pendientes principales

1. Revisar el texto con el asesor y elegir la revista.
2. Agregar el ORCID de ambos autores.
3. Medir la línea base del proceso manual (propuestas por mes, horas por propuesta, porcentaje con correcciones y tasa de conversión).
4. Fijar los umbrales de éxito con el asesor (Tabla 3).
5. Completar los datos de implementación: LLM y versión, modelo de embeddings, base vectorial, tamaño de fragmento, *top-k* y versión del código.
6. Definir el número de casos de prueba, de participantes y de repeticiones, y el segundo evaluador.
7. Confirmar cómo se aplican el margen y la mano de obra (ecuación 3).
8. Correr el experimento y redactar Resultados, Discusión y Conclusiones; completar la Tabla 4, el resumen y el abstract.
9. Confirmar la relación del autor con la empresa (conflicto de intereses), el financiamiento y si se necesita un comité de ética.

## Regenerar el Word y la figura

```bash
python paper/figures/make_figure1.py
python paper/build_docx.py
```
