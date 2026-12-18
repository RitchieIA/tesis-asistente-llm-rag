# Guion de exposición: asistente LLM + RAG

Total: unas 550 palabras, de 4 a 5 minutos leídas con calma. El resto de los 10 minutos es margen para pausas, señalar cifras en pantalla y preguntas.

## Diapositiva 1. Portada (1 min)

Buenas noches. Mi proyecto propone un asistente con inteligencia artificial que, a partir del requerimiento del cliente, genera la propuesta técnico-económica completa de un sistema de videovigilancia: lista de equipos, cálculos y cotización. Trabajo en seguridad electrónica en el Cusco y el caso de estudio es una empresa integradora Hikvision de la región, con datos reales de cotizaciones de 2022 a 2026.

## Diapositiva 2. Problema (2 min)

Hoy, en una integradora, cada propuesta se arma a mano. El especialista interpreta lo que pide el cliente, elige equipos, calcula almacenamiento, ancho de banda y PoE, arma la lista de materiales y cotiza. Les muestro datos reales de mis cotizaciones: para el mismo grifo en Urubamba hice dos propuestas, una de 1,830 y otra de 3,440 dólares; la diferencia era una sola cámara lectora de placas que representaba el 41% del proyecto. Mis propuestas van desde 1,349 soles en un kit pequeño hasta 27 mil en un condominio. Decidir bien y rápido depende de la experiencia de pocas personas, y los precios cambian cada año.

## Diapositiva 3. Solución (2 min)

La solución es un asistente en cinco pasos. El cliente describe su necesidad en lenguaje natural. El componente RAG recupera la información de la empresa: catálogo, fichas técnicas, más de 30 propuestas pasadas y mis precios de 2022 a 2026. Un modelo de lenguaje, como agente, interpreta el pedido, elige los equipos y redacta. Los cálculos de almacenamiento, ancho de banda y PoE, y la compatibilidad de equipos, los hacen herramientas de código y reglas, porque los antecedentes muestran que los LLM no son confiables para calcular. El resultado es la propuesta completa.

## Diapositiva 4. Objetivos e hipótesis (2 min)

El objetivo general es desarrollar y evaluar el asistente. La hipótesis general es que reduce significativamente el tiempo de elaboración sin disminuir la exactitud. Cada objetivo específico tiene un criterio medible: propuestas completas en todos los casos de prueba, al menos 50% menos de tiempo, F1 de 0,85 en la lista de equipos comparada con la del especialista, error del monto menor al 10% y aceptación de 4 sobre 5 con el modelo TAM. Uso Design Science Research, y los umbrales los ajustaré con el asesor cuando mida la línea base.

## Diapositiva 5. Viabilidad (1 min 30 s)

El proyecto es viable porque los datos ya existen. Tengo más de 30 propuestas reales y precios unitarios de 2022 a 2026, que serán la base de conocimiento del RAG. Las reglas de cálculo vienen de guías técnicas de Hikvision, por ejemplo el consumo de ancho de banda por resolución y las distancias máximas de cableado. Y tengo la certificación HCSA de Hikvision y experiencia en proyectos de hoteles, grifos, condominios y en el sistema de cámaras de una municipalidad, lo que me permite validar las propuestas del asistente como especialista.

## Diapositiva 6. Antecedentes y cierre (1 min 30 s)

En los antecedentes encontré tres cosas. Los sistemas RAG sobre documentos históricos mejoran la generación de propuestas y licitaciones. Pero los LLM fallan al calcular precios y validar configuraciones, así que esas tareas deben ir a código y reglas. Y no encontré estudios que integren todo esto para propuestas de videovigilancia, ni aplicados a integradores en el Perú. Ese es el vacío que cubre mi tesis. Muchas gracias, quedo atento a sus comentarios.
