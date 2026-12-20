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
| [`paper/`](paper/) | Borrador del artículo derivado (plantilla Frontiers, en inglés); resultados pendientes |

## Estado

Proyecto de tesis en etapa de planteamiento y marco teórico (seminario de investigación). La implementación del prototipo se agregará en este repositorio.

> Los datos de clientes, cotizaciones originales y listas de precios no se publican en este repositorio.
