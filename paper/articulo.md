---
lang: es-PE
---

::: {custom-style="Title"}
Asistente basado en modelos de lenguaje de gran escala, recuperación de conocimiento y reglas de diseño para generar propuestas técnico-económicas de videovigilancia en una pequeña empresa integradora del Cusco
:::

::: {custom-style="Subtitle"}
A large language model assistant grounded in company knowledge, deterministic tools and design rules to generate video surveillance proposals in a small integrator in Cusco
:::

::: {custom-style="Autores"}
Richar Quispe Curampa^1^ · Luis Antonio Bravo Roldan^1^
:::

::: {custom-style="Afiliacion"}
^1^ Unidad de Posgrado, Facultad de Ingeniería de Sistemas e Informática, Universidad Nacional Mayor de San Marcos, Lima, Perú.\
Autor de correspondencia: Richar Quispe Curampa, richar.quispec@unmsm.edu.pe\
ORCID: [PENDIENTE: ORCID de ambos autores]
:::

::: {custom-style="Encabezado resumen"}
Resumen
:::

::: {custom-style="Resumen"}
Las pequeñas empresas integradoras de seguridad electrónica elaboran a mano cada propuesta técnico-económica de videovigilancia: un especialista interpreta el pedido del cliente, elige cámaras y grabadores, calcula almacenamiento, ancho de banda y alimentación por Ethernet (PoE), arma la lista de materiales y la cotiza con costos locales. El proceso es lento, depende de pocos expertos y presenta omisiones. Las herramientas de los fabricantes parten de un plano y de un solo catálogo, y los modelos de lenguaje de gran escala (LLM) cometen errores al calcular precios y validar configuraciones. Siguiendo la metodología de investigación en ciencia del diseño, se diseñó un asistente que separa cuatro responsabilidades: un LLM que interpreta el requerimiento y propone el diseño; una generación aumentada por recuperación (RAG) sobre el catálogo, las fichas técnicas, más de 30 propuestas históricas (2022-2026) y las listas de precios fechadas de la empresa; herramientas deterministas que realizan todos los cálculos; y un validador de reglas que rechaza configuraciones incompatibles y devuelve las violaciones al LLM. El asistente se evalúa en una integradora Hikvision del Cusco, Perú, frente al proceso manual y a dos configuraciones reducidas (solo LLM; LLM con RAG sin herramientas ni reglas), mediante la completitud de la propuesta, el tiempo de elaboración, la precisión, exhaustividad y F1 de la lista de equipos, el error porcentual absoluto medio (MAPE) del monto y la aceptación según el modelo TAM. [PENDIENTE: resultados principales.] [PENDIENTE: conclusión sobre las hipótesis.] El estudio aporta un protocolo de evaluación de asistentes de cotización reutilizable en otros dominios técnicos y evidencia sobre el uso de LLM en pequeñas empresas de una economía emergente.
:::

::: {custom-style="Palabras clave"}
**Palabras clave:** modelos de lenguaje de gran escala; generación aumentada por recuperación; cotización; lista de materiales; videovigilancia; ciencia del diseño.
:::

::: {custom-style="Encabezado resumen"}
Abstract
:::

::: {custom-style="Resumen"}
Small electronic security integrators prepare every technical-economic proposal for video surveillance by hand: a specialist interprets the client's request, selects cameras and recorders, sizes storage, bandwidth and Power over Ethernet (PoE), builds the bill of materials and prices it with local costs. The process is slow, depends on few experts and is prone to omissions. Vendor tools start from a floor plan and a single catalog, and large language models (LLMs) make errors when pricing and validating configurations. Following Design Science Research, we designed an assistant that separates four concerns: an LLM that parses the requirement and drafts the design; retrieval-augmented generation (RAG) over the company's catalog, datasheets, more than 30 past proposals (2022-2026) and dated price lists; deterministic tools that perform every calculation; and a rule validator that rejects incompatible configurations and returns violations to the LLM. The assistant is evaluated in a Hikvision integrator in Cusco, Peru, against the manual process and two ablated configurations (LLM only; LLM with RAG but without tools and rules), using proposal completeness, preparation time, precision, recall and F1 of the bill of materials, mean absolute percentage error (MAPE) of the quoted amount and acceptance under the Technology Acceptance Model. [PENDING: main results.] [PENDING: conclusion on the hypotheses.] The study contributes a reusable evaluation protocol for quotation assistants and evidence on LLM adoption in small firms of an emerging economy.
:::

::: {custom-style="Palabras clave"}
**Keywords:** large language models; retrieval-augmented generation; quotation; bill of materials; video surveillance; design science.
:::

# 1. Introducción

La videovigilancia sobre protocolo de internet (IP) es uno de los servicios tecnológicos de mayor demanda en hogares, comercios, hoteles, instituciones públicas y empresas del Perú. Un sistema IP combina cámaras, grabadores de video en red (NVR), discos, conmutadores con alimentación por Ethernet (PoE), cableado estructurado y software de gestión de video, y cada proyecto debe combinarlos de forma compatible y a un precio competitivo. Antes de ganar un proyecto, la empresa integradora debe entregar una propuesta técnico-económica: un documento que describe la solución, detalla los equipos y materiales, justifica el dimensionamiento de almacenamiento y red, y cotiza el monto total.

En las integradoras pequeñas esta propuesta se elabora a mano. El especialista interpreta el pedido del cliente, que suele ser un mensaje breve o las notas de una visita técnica; elige el tipo de cámara de cada punto según su propósito; calcula almacenamiento, ancho de banda y presupuesto PoE; arma la lista de materiales; y la cotiza con listas de proveedores que cambian cada año y con costos locales de mano de obra y cableado. En la empresa estudiada, una integradora Hikvision del Valle Sagrado del Cusco, la revisión de las propuestas emitidas entre 2022 y 2026 muestra cuánto depende el resultado del criterio experto. Para un mismo pedido de un grifo, el especialista preparó una alternativa básica, con una cámara varifocal motorizada para visualizar placas, y una avanzada, en la que una sola cámara de lectura automática de placas (ANPR) representaba el 41 % del valor del proyecto. El trabajo de campo también muestra el costo de las propuestas incompletas: sistemas instalados sin PoE suficiente, sin protección eléctrica o con materiales no certificados fallan poco después de su instalación.

Los fabricantes han empezado a ofrecer herramientas de diseño. En 2026 Hikvision lanzó, dentro de su plataforma para socios, un diseñador que convierte un plano en un sitio virtual, permite ubicar cámaras de la marca y genera una cotización (Hikvision, 2026). Sin embargo, estas herramientas parten de un plano ya disponible, se limitan a un catálogo y no incorporan la mano de obra, el cableado, los márgenes ni las reglas propias del integrador. El paso previo, interpretar un requerimiento escrito en lenguaje natural, y el paso posterior, producir una propuesta completa y verificable, siguen siendo manuales.

Los modelos de lenguaje de gran escala (LLM) pueden generar documentos técnicos y comerciales, y la generación aumentada por recuperación (RAG) les permite responder a partir de los documentos de una organización (Gao et al., 2023; Lewis et al., 2020). La RAG sobre documentos históricos se ha usado para generar documentos de licitación (Zhao y Li, 2024), y asistentes LLM multiagente se han usado para apoyar cotizaciones B2B (Liu y Du, 2026). Al mismo tiempo, los LLM de propósito general cometen errores importantes en estimaciones de costos cuando carecen de conocimiento del dominio (Wu et al., 2025), y los configuradores basados solo en LLM incumplen requisitos sintácticos, semánticos y de fabricabilidad si no se combinan con un motor de reglas (Valerio et al., 2026). Ambas líneas de trabajo sugieren un diseño en el que el LLM se encarga del lenguaje y del criterio, los documentos de la empresa aportan el conocimiento, y los cálculos y las verificaciones de compatibilidad se delegan a código determinista. No se identificaron estudios que construyan y evalúen un asistente de este tipo para propuestas de videovigilancia, ni para pequeñas integradoras del Perú.

Este artículo presenta el diseño y la evaluación de ese asistente siguiendo la metodología de investigación en ciencia del diseño (Peffers et al., 2007). Las preguntas de investigación son: (P1) ¿qué arquitectura, que combine un LLM, RAG, herramientas de cálculo y reglas de compatibilidad, permite generar propuestas completas a partir del requerimiento del cliente?; (P2) ¿en qué medida el asistente reduce el tiempo de elaboración frente al proceso manual?; (P3) ¿qué exactitud alcanza la lista de equipos generada frente a la del especialista y cuánto aporta la recuperación?; (P4) ¿qué error tiene el monto cotizado frente al de la propuesta aprobada?; y (P5) ¿cómo aceptan el asistente el personal técnico y el comercial? Los aportes son: (a) un artefacto cuya arquitectura separa responsabilidades neuronales y simbólicas para la cotización en un dominio no estudiado; (b) un protocolo de evaluación reproducible que combina tiempo, F1 por ítem, MAPE y el modelo de aceptación tecnológica (TAM); y (c) evidencia empírica de una pequeña empresa de una economía emergente.

# 2. Trabajos relacionados

## 2.1. LLM para cotizaciones y propuestas

Liu y Du (2026) construyeron LoMASA, un asistente de ventas multiagente que se ejecuta localmente para cotizaciones B2B: un modelo de 35 mil millones de parámetros toma cada decisión y estima su confianza, y un segundo modelo redacta respuestas en caso de incertidumbre. Todos los precios, márgenes y opciones se calculan con código y no con el LLM. En 500 episodios simulados con 1512 decisiones, el vendedor solo tuvo que decidir el 19,5 % de los casos, el 38 % se resolvió de forma automática con una exactitud de 0,894, igual a la de una línea base por reglas, y las violaciones del margen mínimo bajaron de 4,53 % a 2,61 %. Zhao y Li (2024) propusieron un marco que recupera plantillas históricas de licitación similares, completa sus campos con agentes interactivos y consulta una base de conocimiento de compras construida con GraphRAG; con 1406 documentos del sector médico obtuvo 77,74 puntos frente a 12,55 del LLM sin el marco. Ambos estudios respaldan la reutilización de documentos históricos de la organización y la separación entre el LLM y la aritmética.

## 2.2. LLM en configuración de productos y presupuestos técnicos

Valerio et al. (2026) analizaron la configuración de productos industriales con LLM en Siemens y encontraron que los configuradores basados solo en LLM no cumplían requisitos sintácticos, semánticos ni de fabricabilidad. Entre tres estrategias neurosimbólicas, la inferencia híbrida, en la que un motor de reglas restringe la salida del LLM, resultó la más madura porque no requiere reentrenamiento y garantiza la validez por construcción. Wu et al. (2025) presentaron CEQuest, una prueba de referencia para estimación en construcción, y mostraron que cinco LLM actuales, entre ellos GPT-4.1 y Llama 3.3, aún tienen un amplio margen de mejora y necesitan conocimiento del dominio. En diseño arquitectónico, Text2BIM usa cuatro agentes LLM y un verificador basado en reglas que guía correcciones iterativas, y supera una tasa promedio de cumplimiento de reglas de 0,95 en la mayoría de configuraciones (Du et al., 2024); por su parte, un modelo de 14 mil millones de parámetros ajustado con LoRA mejoró 21 % frente a su modelo base en tareas de diseño BIM (Lin et al., 2026). La lección común es que los LLM necesitan conocimiento del dominio o verificación explícita, y de preferencia ambos.

## 2.3. RAG sobre documentación técnica

Soman y Roychowdhury (2024) observaron que los fragmentos largos reducen la confiabilidad de los embeddings en documentos técnicos, que la búsqueda a nivel de oración mejora el contexto recuperado y que separar los términos de un glosario de sus definiciones mejora la recuperación. Golden-Retriever identifica la jerga de la consulta, la resuelve con un diccionario y reescribe la pregunta antes de recuperar, y superó en promedio en 57,3 % al LLM sin recuperación y en 35,0 % a la RAG estándar en seis dominios industriales (An et al., 2024). Hasan et al. (2025) construyeron cinco sistemas RAG y, en un estudio con 100 participantes, encontraron que la calidad de los documentos, el tamaño de los fragmentos y la presentación de las fuentes influyen en la calidad de las respuestas y en la confianza del usuario. Las fichas técnicas y propuestas de videovigilancia abundan en códigos de modelo y siglas (NVR, PoE, H.265, WDR, DORI), lo que motiva las decisiones de fragmentación y de glosario descritas en la sección 3.3.

## 2.4. Ubicación de cámaras y herramientas de fabricantes

La ubicación óptima de cámaras se ha formulado como un problema de cobertura resuelto con programación lineal entera binaria y heurísticas (Hörster y Lienhart, 2006) y, más recientemente, con formulaciones de máxima cobertura con presupuesto y muestreo adaptativo (Kumar et al., 2024). Las herramientas comerciales combinan ya la ubicación sobre plano con la cotización (Hikvision, 2026). Este trabajo es complementario: parte del requerimiento en lenguaje natural, sin plano, y termina en una propuesta completa con costos locales; la ubicación geométrica queda fuera de su alcance.

## 2.5. Efectos de la IA generativa en la productividad

En un estudio de campo con 5172 agentes de atención al cliente, el acceso a un asistente de IA generativa aumentó la productividad en 15 %, con mayores beneficios para los trabajadores con menos experiencia (Brynjolfsson et al., 2025). En un experimento controlado con tareas de redacción profesional, ChatGPT redujo el tiempo en alrededor de 40 % y aumentó la calidad en 18 % (Noy y Zhang, 2023). Estos resultados sustentan la hipótesis de reducción del tiempo, aunque corresponden a tareas centradas en texto, mientras que elaborar una propuesta exige además decisiones técnicas y cálculos correctos.

## 2.6. Vacío de investigación

La Tabla 1 resume los estudios más cercanos. Los antecedentes muestran que (a) los LLM con recuperación de documentos históricos de la organización generan mejores documentos comerciales y técnicos que un LLM aislado; (b) los LLM no son confiables para calcular precios ni validar compatibilidades, tareas que deben delegarse a código y reglas; y (c) la IA generativa puede reducir el tiempo de la redacción profesional. No se identificaron estudios que integren estos elementos para generar propuestas técnico-económicas de videovigilancia, ni estudios que evalúen un asistente de este tipo en pequeñas integradoras del Perú o de mercados emergentes comparables.

::: {custom-style="Caption"}
**Tabla 1**\
*Estudios relacionados más cercanos y su relación con este trabajo*
:::

| Estudio | Dominio | Técnica | Datos | Aporte a este trabajo |
|---|---|---|---|---|
| Liu y Du (2026) | Cotización B2B | LLM multiagente; precios calculados con código | 500 episodios simulados | El LLM no calcula precios |
| Zhao y Li (2024) | Licitaciones | LLM + GraphRAG | 1406 documentos | Reutilizar documentos históricos |
| Valerio et al. (2026) | Configuración industrial | LLM + motor de reglas | Evaluaciones internas | Validación por reglas |
| Wu et al. (2025) | Presupuestos de construcción | Comparación de 5 LLM | CEQuest | Los LLM generales no bastan |
| Du et al. (2024) | Diseño BIM | LLM multiagente + verificador | 25 instrucciones | Del texto a un diseño verificado |
| Soman y Roychowdhury (2024) | Documentos técnicos | RAG | Experimentos de fragmentación | Diseño de la base de conocimiento |
| An et al. (2024) | Conocimiento industrial | RAG agéntica con diccionario | 6 dominios | Glosario del dominio |
| Hörster y Lienhart (2006); Kumar et al. (2024) | Videovigilancia | Programación entera; máxima cobertura | Experimentos numéricos | Ubicación de cámaras (fuera de alcance) |
| Hikvision (2026) | Videovigilancia | Diseñador sobre plano con cotización | Herramienta comercial | Parte de un plano; un catálogo |
| Este estudio | Propuestas de videovigilancia | LLM + RAG + herramientas + reglas | ≥ 30 propuestas reales | Requerimiento → propuesta completa local |

::: {custom-style="Nota de tabla"}
*Nota.* Elaboración propia a partir de los estudios citados.
:::

# 3. Metodología

## 3.1. Diseño de la investigación

Se siguen las seis actividades de la metodología de investigación en ciencia del diseño (Peffers et al., 2007), resumidas en la Tabla 2. El artefacto es el asistente; su utilidad se demuestra con casos reales (proposición P1) y se evalúa experimentalmente frente a cuatro hipótesis (Tabla 3). Los umbrales de éxito se fijaron antes de recoger los datos y son preliminares. [PENDIENTE: ajustar los umbrales con el asesor una vez medida la línea base del proceso manual.]

::: {custom-style="Caption"}
**Tabla 2**\
*Actividades de la investigación en ciencia del diseño aplicadas en este estudio*
:::

| Actividad (Peffers et al., 2007) | En este estudio |
|---|---|
| 1. Identificación del problema y motivación | Elaboración manual y dependiente de expertos, con omisiones; revisión de propuestas 2022-2026; medición de la línea base |
| 2. Objetivos de la solución | Requisitos de diseño RD1-RD5; criterios de éxito de la Tabla 3 |
| 3. Diseño y desarrollo | Arquitectura de la Figura 1; base de conocimiento; herramientas; reglas |
| 4. Demostración | Generación de propuestas completas para casos históricos (P1) |
| 5. Evaluación | Comparación de C0-C3 en tiempo, F1, MAPE, violaciones de reglas y TAM (HE1-HE4) |
| 6. Comunicación | Tesis de maestría, este artículo y el repositorio de código abierto |

::: {custom-style="Caption"}
**Tabla 3**\
*Proposición, hipótesis y criterios de éxito preliminares*
:::

| Código | Enunciado | Criterio de éxito |
|---|---|---|
| P1 | La arquitectura genera propuestas completas a partir del requerimiento | Lista de equipos, cálculos y cotización en el 100 % de los casos de prueba |
| HE1 | El asistente reduce significativamente el tiempo promedio de elaboración | Reducción ≥ 50 % (*p* < 0,05) |
| HE2 | La lista de equipos generada es exacta frente a la del especialista, y C3 supera a C1 | F1 por ítem ≥ 0,85; diferencia significativa a favor de C3 (*p* < 0,05) |
| HE3 | El monto cotizado se aproxima al monto aprobado | MAPE < 10 % |
| HE4 | El personal técnico y comercial acepta el asistente | Promedio ≥ 4 de 5 en utilidad y facilidad de uso percibidas |

::: {custom-style="Nota de tabla"}
*Nota.* Umbrales preliminares, a confirmar con el asesor después de medir la línea base.
:::

## 3.2. Contexto del caso

El caso es una microempresa que diseña, vende e instala sistemas de videovigilancia Hikvision en la provincia de Urubamba, Cusco. Sus proyectos van desde kits pequeños para viviendas y comercios hasta hoteles con radioenlaces y torres, condominios con troncales de fibra óptica y un sistema municipal con nodos PTZ. El primer autor es el especialista de la empresa y cuenta con la certificación Hikvision Certified Security Associate (HCSA-Security). La empresa conserva más de 30 propuestas emitidas entre 2022 y 2026 y las listas de precios de proveedores del mismo periodo, que forman la base de conocimiento del asistente. [PENDIENTE: línea base del proceso manual: propuestas por mes, tiempo promedio de elaboración en horas, porcentaje de propuestas corregidas y tasa de conversión.]

## 3.3. Diseño del artefacto

### Requisitos de diseño

A partir del análisis del problema se definieron cinco requisitos: (RD1) aceptar un requerimiento escrito en español, con información incompleta o ambigua; (RD2) sustentar cada equipo en el catálogo y las propuestas pasadas de la empresa, y cada precio en una lista fechada; (RD3) calcular de forma determinista el almacenamiento, el ancho de banda, el PoE y los montos; (RD4) garantizar que la configuración entregada cumpla reglas explícitas de compatibilidad; y (RD5) producir la propuesta en el formato de la empresa para que el especialista la revise y edite antes de enviarla.

### Arquitectura

La Figura 1 muestra la arquitectura, compuesta por seis elementos:

1. **Requerimiento del cliente.** Texto libre: un mensaje, un correo o las notas de la visita técnica.

2. **Intérprete del requerimiento (LLM).** El LLM convierte el texto en una especificación estructurada validada con un esquema JSON: sitios, puntos de vigilancia, propósito de cada punto expresado como nivel DORI (detección, observación, reconocimiento, identificación; IEC 62676-4), condiciones interiores o exteriores, horas de grabación por día, días de retención, infraestructura existente y conectividad. Si falta un dato obligatorio, el intérprete pregunta al usuario o aplica un valor por defecto documentado y lo señala en la propuesta.

3. **Agente de diseño (LLM).** Siguiendo el patrón ReAct (Yao et al., 2023), el agente alterna razonamiento y acciones: recupera propuestas análogas y productos candidatos, propone una lista de equipos, llama a las herramientas de cálculo y corrige el borrador cuando el validador informa violaciones, hasta un número máximo de iteraciones.

4. **Herramientas deterministas.** Funciones que calculan almacenamiento, ancho de banda, presupuesto PoE, longitudes de cable y precios (ecuaciones 1 a 3). El LLM nunca produce un número que aparezca en la cotización.

5. **Validador de reglas.** Un motor de reglas verifica los canales y el ancho de banda de entrada del NVR, las bahías y la capacidad máxima de discos, los puertos y el presupuesto PoE de los conmutadores, el límite de 90 m del cableado de par trenzado, la presencia de accesorios obligatorios (discos, soportes, protección eléctrica, UPS) y que cada ítem exista en el catálogo con un precio vigente. Las violaciones vuelven al agente como mensajes estructurados, según la inferencia híbrida neurosimbólica recomendada por Valerio et al. (2026).

6. **Propuesta.** Una plantilla genera la descripción técnica, la lista de materiales, los cálculos y la cotización en el formato de la empresa, con enlaces a las fuentes recuperadas. Un especialista la revisa antes de enviarla al cliente.

::: {custom-style="Caption"}
**Figura 1**\
*Arquitectura del asistente*
:::

![](figures/figura1_arquitectura.png){width=16cm}

::: {custom-style="Nota de tabla"}
*Nota.* Azul: componentes neuronales (LLM); verde: componentes simbólicos y deterministas; amarillo: base de conocimiento de la empresa; gris: entrada y salida. El validador devuelve las violaciones al agente hasta obtener una configuración válida. Elaboración propia.
:::

### Base de conocimiento

La base de conocimiento tiene cuatro colecciones: (a) el catálogo y las fichas técnicas, con un registro por modelo y atributos estructurados (resolución, lente, tasa de bits, clase y consumo PoE, canales y ancho de banda del NVR); (b) las propuestas pasadas, segmentadas en requerimiento, justificación del diseño, lista de equipos y cotización; (c) las listas de precios con su fecha de vigencia, de modo que cada propuesta se cotiza con la lista vigente en su fecha; y (d) guías de diseño y un glosario de términos y códigos de modelo. Siguiendo a Soman y Roychowdhury (2024) y a An et al. (2024), los registros estructurados se indexan en fragmentos cortos, el glosario se indexa por separado y la consulta se amplía con términos del glosario antes de la recuperación. [PENDIENTE: modelo de embeddings, base vectorial, tamaño de fragmento y *top-k* utilizados.]

### Cálculos

El almacenamiento, en terabytes, para un sistema de *N* cámaras es:

$$S_{\text{TB}} = \sum_{i=1}^{N} \frac{b_i \cdot 3600 \cdot h_i \cdot d_i}{8 \times 10^{6}} \qquad (1)$$

donde $b_i$ es la tasa de bits de la cámara *i* en Mbps, $h_i$ las horas de grabación por día y $d_i$ los días de retención. La tasa de bits depende de la resolución, los cuadros por segundo y el códec; H.265 la reduce frente a H.264 con calidad equivalente (Sullivan et al., 2012). Las tasas de referencia para cámaras fijas provienen de la guía de diseño de red del fabricante (aproximadamente 2 Mbps a 720p, 3 Mbps a 1080p, 4 Mbps a 3 MP y 6 Mbps a 5 MP; Hikvision, s.f.), y a las cámaras PTZ se les asignan valores mayores.

El ancho de banda de entrada del grabador y el presupuesto PoE de cada conmutador deben cumplir:

$$\sum_{i \in \text{NVR}} b_i \le B_{\text{NVR}}, \qquad \sum_{i \in \text{SW}_k} p_i \le P_{\text{SW}_k} \qquad (2)$$

donde $B_{\text{NVR}}$ es el ancho de banda máximo de entrada del grabador, $p_i$ el consumo de la cámara *i* y $P_{\text{SW}_k}$ el presupuesto PoE del conmutador *k*.

El monto cotizado es:

$$A = \Big(\sum_{j} q_j \, u_j(t) + L + C\Big)(1 + m)(1 + \tau) \qquad (3)$$

donde $q_j$ es la cantidad del ítem *j*, $u_j(t)$ su precio unitario en la lista vigente en la fecha *t*, $L$ el costo de mano de obra (por punto instalado), $C$ el costo de cableado y materiales, $m$ el margen y $\tau$ el impuesto general a las ventas (IGV, 18 % en el Perú). [PENDIENTE: confirmar cómo aplica la empresa el margen y la mano de obra, y ajustar la ecuación 3.]

## 3.4. Evaluación

### Conjunto de prueba

Cada propuesta histórica se convierte en un caso de prueba con tres elementos: el texto original del requerimiento (o, si no se registró, una reconstrucción redactada a partir de las notas de la visita y validada por el especialista), la lista de equipos del especialista como referencia y el monto de la propuesta aprobada. Se eliminan los nombres de clientes, las direcciones y cualquier dato personal. Para evitar fugas de información se aplica un protocolo de dejar uno fuera: antes de ejecutar cada caso se retiran del índice de recuperación la propuesta evaluada y cualquier otra del mismo cliente, y el caso se cotiza con la lista de precios vigente en su fecha original. [PENDIENTE: número final de casos y su distribución por tipo y tamaño de proyecto.]

### Configuraciones comparadas

Se comparan cuatro condiciones: **C0**, el proceso manual del especialista; **C1**, el LLM solo, con la misma instrucción pero sin recuperación, herramientas ni reglas; **C2**, el LLM con RAG, sin herramientas ni reglas; y **C3**, el asistente completo. C1 y C2 permiten aislar el aporte de la recuperación y de los componentes simbólicos. Todas las configuraciones automáticas usan el mismo LLM, temperatura 0 y semilla fija cuando el proveedor lo permite; cada caso se ejecuta [PENDIENTE: número] veces para estimar la variabilidad.

### Métricas

La *completitud* es la proporción de casos cuya salida contiene lista de equipos, cálculos y cotización. El *tiempo de elaboración* se mide desde la recepción del requerimiento hasta tener una propuesta lista para enviar, incluida la revisión del especialista en C3. La *exactitud de la lista de equipos* compara cada ítem generado con la lista de referencia: un ítem es verdadero positivo si coincide en categoría y en modelo, o en un modelo que el especialista considera equivalente en función y especificaciones. La precisión *P*, la exhaustividad *R* y

$$F_1 = \frac{2PR}{P+R} \qquad (4)$$

se calculan por caso y se promedian a nivel micro. El *error del monto* es:

$$\text{MAPE} = \frac{100}{n} \sum_{i=1}^{n} \left| \frac{A_i - F_i}{A_i} \right| \qquad (5)$$

donde $A_i$ es el monto aprobado y $F_i$ el monto generado. También se reportan la *tasa de violaciones de reglas* de cada configuración antes de la validación y las métricas RAGAS de fidelidad, relevancia de la respuesta y relevancia del contexto (Es et al., 2023). La *aceptación* se mide con un cuestionario Likert de cinco puntos adaptado de las escalas de utilidad percibida y facilidad de uso percibida del TAM (Davis, 1989). [PENDIENTE: ítems finales del cuestionario y su confiabilidad (alfa de Cronbach).]

### Procedimiento y análisis estadístico

El tiempo se mide con un diseño intrasujeto: cada participante elabora un grupo de propuestas a mano y otro con el asistente, con los grupos de casos y el orden contrabalanceados. [PENDIENTE: número y perfil de los participantes y casos por participante.] Como las muestras son pequeñas y las diferencias pueden no ser normales, las diferencias pareadas se contrastan con la prueba de rangos con signo de Wilcoxon y se informan con el tamaño del efecto *r* e intervalos de confianza bootstrap al 95 %; la misma prueba compara el F1 de C3 y C1 por caso. El nivel de significancia es 0,05. Para limitar el sesgo del evaluador, dado que el primer autor es también el especialista de referencia, las equivalencias de ítems las codifica también un segundo técnico certificado y la concordancia se informa con el kappa de Cohen. [PENDIENTE: perfil del segundo evaluador.]

## 3.5. Implementación

[PENDIENTE: LLM y versión, modelo de embeddings, base vectorial, marco de orquestación, hardware y versión del repositorio usada en los experimentos.] El código fuente está disponible en el repositorio del proyecto (ver Disponibilidad de datos).

## 3.6. Consideraciones éticas

La participación del personal es voluntaria y con consentimiento informado por escrito. Las propuestas históricas se anonimizan antes de indexarlas y no se publican datos de clientes, cotizaciones originales ni listas de precios de proveedores. [PENDIENTE: confirmar si la universidad exige la aprobación de un comité de ética para el estudio con usuarios.]

# 4. Resultados

> **[PENDIENTE: esta sección se redactará cuando se completen la línea base y los experimentos. Este borrador no contiene resultados.]**

## 4.1. Demostración del artefacto (P1)

[PENDIENTE: describir uno o dos casos anonimizados de principio a fin, del texto del requerimiento a la propuesta, e informar la completitud en todos los casos de prueba.]

## 4.2. Tiempo de elaboración (HE1)

[PENDIENTE: media y mediana del tiempo en C0 y C3, reducción porcentual, prueba de Wilcoxon, tamaño del efecto e intervalo de confianza.]

## 4.3. Exactitud de la lista de equipos (HE2)

[PENDIENTE: precisión, exhaustividad y F1 de C1, C2 y C3 (Tabla 4); comparación entre C3 y C1; análisis de las omisiones y sustituciones más frecuentes.]

## 4.4. Error del monto cotizado (HE3)

[PENDIENTE: MAPE de C1, C2 y C3 (Tabla 4); error según el tamaño del proyecto.]

## 4.5. Violaciones de reglas y calidad de la recuperación

[PENDIENTE: porcentaje de borradores con al menos una violación antes de la validación, por tipo de regla; número de iteraciones del agente; métricas RAGAS.]

## 4.6. Aceptación del usuario (HE4)

[PENDIENTE: promedios de utilidad y facilidad de uso percibidas, confiabilidad y comentarios de los participantes.]

::: {custom-style="Caption"}
**Tabla 4**\
*Resultados por configuración*
:::

| Configuración | Completitud (%) | Precisión | Exhaustividad | F1 | MAPE (%) | Borradores con violaciones (%) | Tiempo (min) |
|---|---|---|---|---|---|---|---|
| C0 Manual (especialista) | — | ref. | ref. | ref. | — | — | [PEND.] |
| C1 Solo LLM | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] |
| C2 LLM + RAG | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] |
| C3 Asistente completo | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] | [PEND.] |

::: {custom-style="Nota de tabla"}
*Nota.* [PENDIENTE: completar con los resultados del experimento.]
:::

# 5. Discusión

[PENDIENTE: revisar esta sección con los resultados reales. Los párrafos siguientes plantean los puntos a discutir.]

El diseño separa lo que los LLM hacen bien, interpretar pedidos ambiguos y elegir entre opciones plausibles por analogía con casos pasados, de lo que hacen mal: la aritmética y la garantía de restricciones. La comparación entre C1, C2 y C3 busca mostrar cuánto de la calidad final proviene de la recuperación del conocimiento de la empresa y cuánto de los componentes simbólicos, y extiende a la videovigilancia las observaciones de Valerio et al. (2026) en configuración industrial y de Liu y Du (2026) en cotización B2B. Si se confirma la reducción del tiempo, el resultado se sumaría a la evidencia de Noy y Zhang (2023) y Brynjolfsson et al. (2025) para una tarea que, a diferencia de la redacción o la atención al cliente, combina texto con diseño técnico y precios.

El asistente complementa las herramientas de los fabricantes: la ubicación sobre planos sigue en el diseñador del fabricante, mientras que el asistente cubre el camino del requerimiento a la propuesta con los costos y reglas del integrador. Para las micro y pequeñas integradoras, que suelen depender de uno o dos especialistas, el mayor valor práctico puede estar menos en la velocidad que en la consistencia: menos discos, puertos PoE o protectores olvidados, y una forma de transferir la experiencia del especialista al personal nuevo, como observaron Brynjolfsson et al. (2025) en trabajadores con menos experiencia.

**Limitaciones.** El estudio es un caso único, en una empresa y una marca, con pocas propuestas históricas, lo que limita la generalización. El primer autor diseñó el artefacto y es a la vez el especialista de referencia; la doble codificación por un segundo técnico atenúa este sesgo, pero no lo elimina. Los montos aprobados reflejan también la negociación comercial, por lo que el MAPE mezcla ambas fuentes de variación. Los requerimientos reconstruidos pueden ser más claros que los reales. Las salidas de los LLM no son totalmente deterministas y los resultados dependen de la versión del modelo. Los precios cambian con el tiempo; las listas fechadas controlan este efecto dentro del estudio, pero no en el uso posterior. [PENDIENTE: agregar las limitaciones observadas durante el experimento.]

# 6. Conclusiones

[PENDIENTE: conclusión provisional, a reescribir con los resultados.] Este estudio diseña un asistente basado en LLM que convierte el requerimiento del cliente, escrito en lenguaje natural, en una propuesta técnico-económica completa de videovigilancia, sustentando el modelo en el conocimiento propio de la integradora y delegando los cálculos y la compatibilidad a herramientas deterministas y reglas. También propone un protocolo de evaluación basado en completitud, tiempo, F1 por ítem, MAPE y aceptación tecnológica, reutilizable en asistentes de cotización de otros dominios técnicos. Como trabajo futuro se plantea extender el enfoque a otras marcas e integradoras de la región, integrar la ubicación de cámaras sobre planos y estudiar su efecto en la conversión de propuestas en ventas.

# Declaraciones

**Conflicto de intereses.** El primer autor es propietario y especialista de la empresa integradora donde se evalúa el asistente. [PENDIENTE: confirmar.] El segundo autor declara no tener conflictos de intereses. Hikvision no participó en el estudio.

**Contribución de los autores.** RQC: conceptualización, curación de datos, análisis formal, investigación, metodología, software, visualización y redacción del borrador original. LABR: metodología, supervisión, validación y redacción (revisión y edición).

**Financiamiento.** [PENDIENTE: confirmar.] La investigación no recibió financiamiento externo.

**Uso de inteligencia artificial generativa.** En la preparación de este manuscrito se usó Claude Opus 5.5 (Anthropic) para redactar y editar el texto a partir del proyecto de tesis de los autores y para generar la Figura 1 a partir de su descripción de la arquitectura. Los autores revisaron y editaron el contenido y asumen plena responsabilidad por él.

**Disponibilidad de datos.** El código del asistente, las herramientas de cálculo, las reglas de validación y los scripts de evaluación están disponibles en https://github.com/RitchieIA/tesis-asistente-llm-rag. Las propuestas históricas y las listas de precios no pueden compartirse porque contienen información comercial confidencial de la empresa y de sus clientes. [PENDIENTE: decidir si se publicará un conjunto anonimizado o sintético de requerimientos y listas de equipos de referencia.]

# Referencias

::: {custom-style="Referencia"}
An, Z., Ding, X., Fu, Y.-C., Chu, C.-C., Li, Y. y Du, W. (2024). *Golden-Retriever: High-fidelity agentic retrieval augmented generation for industrial knowledge base* (arXiv:2408.00798). arXiv. https://doi.org/10.48550/arXiv.2408.00798

Brynjolfsson, E., Li, D. y Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics*, *140*(2), 889-942. https://doi.org/10.1093/qje/qjae044

Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly*, *13*(3), 319-340. https://doi.org/10.2307/249008

Du, C., Esser, S., Nousias, S. y Borrmann, A. (2024). *Text2BIM: Generating building models using a large language model-based multi-agent framework* (arXiv:2408.08054). arXiv. https://doi.org/10.48550/arXiv.2408.08054

Es, S., James, J., Espinosa-Anke, L. y Schockaert, S. (2023). *RAGAS: Automated evaluation of retrieval augmented generation* (arXiv:2309.15217). arXiv. https://doi.org/10.48550/arXiv.2309.15217

Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y., Sun, J., Wang, M. y Wang, H. (2023). *Retrieval-augmented generation for large language models: A survey* (arXiv:2312.10997). arXiv. https://doi.org/10.48550/arXiv.2312.10997

Hasan, M. T., Waseem, M., Kemell, K.-K., Khan, A. A., Saari, M. y Abrahamsson, P. (2025). Engineering RAG systems for real-world applications: Design, development, and evaluation. En *Proceedings of the Euromicro Conference on Software Engineering and Advanced Applications (SEAA 2025)*. https://doi.org/10.48550/arXiv.2506.20869

Hikvision. (2026, 24 de marzo). *Guidebook download: Streamlining video surveillance projects with Hikvision's Hik-Partner Pro Designer* [Nota de prensa]. PR Newswire.

Hikvision. (s.f.). *Diseño de red Hikvision: dimensionamiento y criterio de red para sistemas analógico e IP* [Guía técnica].

Hörster, E. y Lienhart, R. (2006). *On the optimal placement of multiple visual sensors* (Informe técnico 2006-18). Universität Augsburg.

Kumar, Y., Bollapragada, R. y Leibowicz, B. D. (2024). *Efficient mathematical programming formulation and algorithmic framework for optimal camera placement* (arXiv:2411.17942). arXiv. https://doi.org/10.48550/arXiv.2411.17942

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S. y Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems*, *33*, 9459-9474.

Lin, J.-R., Cai, Y.-H., Ni, X.-R., Zhou, S. y Pan, P. (2026). *Qwen-BIM: Developing large language model for BIM-based design with domain-specific benchmark and dataset* (arXiv:2602.20812). arXiv. https://doi.org/10.48550/arXiv.2602.20812

Liu, Y. y Du, X. (2026). *LoMASA: A local multi-agent sales assistant with confidence-gated delegation for B2B quoting* (arXiv:2611.11234). arXiv. https://doi.org/10.48550/arXiv.2611.11234

Noy, S. y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, *381*(6654), 187-192. https://doi.org/10.1126/science.adh2586

Peffers, K., Tuunanen, T., Rothenberger, M. A. y Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems*, *24*(3), 45-77. https://doi.org/10.2753/MIS0742-1222240302

Soman, S. y Roychowdhury, S. (2024). *Observations on building RAG systems for technical documents* (arXiv:2404.00657). arXiv. https://doi.org/10.48550/arXiv.2404.00657

Sullivan, G. J., Ohm, J.-R., Han, W.-J. y Wiegand, T. (2012). Overview of the High Efficiency Video Coding (HEVC) standard. *IEEE Transactions on Circuits and Systems for Video Technology*, *22*(12), 1649-1668. https://doi.org/10.1109/TCSVT.2012.2221191

Valerio, D., Kogler, P., Bischof, S., Hubauer, T. y Rangwala, H. (2026). *Neuro-symbolic AI for industrial configuration* (arXiv:2609.29947). arXiv. https://doi.org/10.48550/arXiv.2609.29947

Wu, Y., Wang, L. y Liu, R. (2025). *CEQuest: Benchmarking large language models for construction estimation* (arXiv:2508.16081). arXiv. https://doi.org/10.48550/arXiv.2508.16081

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K. y Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. En *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2210.03629

Zhao, Y. y Li, D. (2024). *A large language model-based framework for semi-structured tender document retrieval-augmented generation* (arXiv:2410.09077). arXiv. https://doi.org/10.48550/arXiv.2410.09077
:::
