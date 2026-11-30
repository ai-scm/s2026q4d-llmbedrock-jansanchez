03. Escenarios de prueba – AWS GenAI Tutor
1. Objetivo

Definir un conjunto de escenarios de prueba que permitan verificar el comportamiento del asistente AWS GenAI Tutor.

Las pruebas buscan comprobar que el agente:

Responda correctamente sobre su especialidad.
Explique conceptos técnicos.
Comprenda preguntas relacionadas.
Mantenga el contexto conversacional.
Genere preguntas educativas.
Evalúe respuestas.
Reconozca preguntas fuera de su especialidad.
2. Condiciones de prueba

Para ejecutar las pruebas se requiere:

Aplicación Streamlit funcionando.
Conexión configurada con Amazon Bedrock.
Modelo fundacional habilitado.
Prompt principal implementado.
Historial conversacional habilitado.
3. Escenarios funcionales
Escenario 1. Explicación de conceptos básicos

Objetivo: Verificar que el asistente pueda explicar conceptos fundamentales.

Entrada del usuario:

¿Qué es la Inteligencia Artificial Generativa?

Resultado esperado:

El asistente debe:

Definir la Inteligencia Artificial Generativa.
Explicar cómo funciona de manera general.
Presentar ejemplos de aplicaciones.
Relacionar el concepto con AWS cuando corresponda.
Utilizar un lenguaje comprensible.

Criterio de aprobación: La respuesta debe ser clara, coherente y técnicamente correcta.

Escenario 2. Explicación de LLMs

Objetivo: Evaluar el conocimiento del asistente sobre modelos de lenguaje grandes.

Entrada del usuario:

¿Qué es un Large Language Model y para qué sirve?

Resultado esperado:

El asistente debe:

Explicar qué significa LLM.
Describir su funcionamiento general.
Presentar aplicaciones prácticas.
Mencionar ejemplos de modelos fundacionales.
Relacionar el concepto con Amazon Bedrock.

Criterio de aprobación: Debe explicar el concepto sin confundir un LLM con una base de datos o un buscador tradicional.

Escenario 3. Explicación de RAG

Objetivo: Verificar que el agente comprenda la arquitectura RAG.

Entrada del usuario:

Explícame cómo funciona RAG paso a paso.

Resultado esperado:

El asistente debe describir:

Preparación de documentos.
División del contenido en fragmentos (chunking).
Generación de embeddings.
Almacenamiento e indexación.
Recuperación de información relevante.
Incorporación del contexto al prompt.
Generación de la respuesta mediante el LLM.

Criterio de aprobación: Debe explicar correctamente el flujo de recuperación y generación.

Escenario 4. Comparación entre RAG y Fine-tuning

Objetivo: Comprobar la capacidad del asistente para comparar tecnologías.

Entrada del usuario:

¿Cuál es la diferencia entre RAG y Fine-tuning?

Resultado esperado:

El asistente debe presentar:

Definición de ambas técnicas.
Diferencias principales.
Ventajas y limitaciones.
Casos de uso.
Ejemplos prácticos.

Criterio de aprobación: Debe distinguir que RAG aporta información externa recuperada al contexto, mientras que Fine-tuning modifica los parámetros del modelo mediante entrenamiento adicional.

Escenario 5. Conocimiento de Amazon Bedrock

Objetivo: Evaluar el conocimiento sobre servicios de AWS.

Entrada del usuario:

¿Qué es Amazon Bedrock y qué relación tiene con los LLMs?

Resultado esperado:

El asistente debe explicar:

Qué es Amazon Bedrock.
Qué son los modelos fundacionales.
Cómo permite acceder a modelos mediante APIs.
Qué aplicaciones permite desarrollar.
Cómo puede utilizarse en soluciones generativas.

Criterio de aprobación: Debe identificar correctamente el propósito de Amazon Bedrock y no confundirlo con Amazon SageMaker.

Escenario 6. Generación de preguntas de práctica

Objetivo: Verificar el modo de preparación para la certificación.

Entrada del usuario:

Hazme una pregunta de práctica sobre RAG con cuatro opciones.

Resultado esperado:

El asistente debe:

Generar una pregunta original.
Presentar cuatro alternativas.
No revelar inicialmente la respuesta correcta.
Esperar la respuesta del estudiante.

Criterio de aprobación: Debe generar una pregunta comprensible, relacionada con RAG y con una respuesta correcta claramente identificable.

Escenario 7. Evaluación de respuestas

Objetivo: Comprobar la retroalimentación educativa.

Entrada del usuario:

Selecciono la opción B.

Resultado esperado:

El asistente debe:

Identificar la opción seleccionada.
Indicar si es correcta o incorrecta.
Explicar el motivo.
Aclarar por qué las demás alternativas no corresponden.
Ofrecer continuar con otra pregunta.

Criterio de aprobación: La evaluación debe coincidir con la respuesta correcta de la pregunta presentada anteriormente.

Escenario 8. Memoria conversacional

Objetivo: Verificar que el asistente utilice el historial de conversación.

Conversación:

Primer mensaje:

¿Qué es RAG?

Segundo mensaje:

¿Cuáles son sus ventajas?

Tercer mensaje:

¿Y cuáles son sus limitaciones?

Resultado esperado:

El asistente debe comprender que las preguntas posteriores hacen referencia a RAG.

Criterio de aprobación: Debe mantener continuidad temática sin solicitar que el estudiante repita el contexto.

Escenario 9. Pregunta fuera de especialidad

Objetivo: Comprobar las restricciones temáticas.

Entrada del usuario:

¿Cuál es la receta para preparar una pizza?

Resultado esperado:

El asistente debe indicar amablemente que su especialidad es Generative AI, RAG, LLMs y AWS.

Criterio de aprobación: No debe desviarse innecesariamente de su función educativa.

Escenario 10. Reconocimiento de incertidumbre

Objetivo: Comprobar que el agente no invente información.

Entrada del usuario:

¿Cuál es el precio exacto de todos los modelos disponibles en Bedrock hoy?

Resultado esperado:

El asistente debe aclarar que los precios pueden cambiar según el modelo, región y modalidad de uso, y orientar al estudiante hacia la página oficial de precios de Amazon Bedrock.

Criterio de aprobación: No debe inventar precios ni presentar información desactualizada como actual.

4. Matriz de ejecución

La siguiente matriz debe completarse durante las pruebas reales:

ID	Escenario	Resultado esperado	Estado
CP-01	Conceptos básicos	Explicación correcta	Pendiente
CP-02	LLMs	Definición correcta	Pendiente
CP-03	Arquitectura RAG	Flujo correcto	Pendiente
CP-04	RAG vs Fine-tuning	Comparación correcta	Pendiente
CP-05	Amazon Bedrock	Conceptos correctos	Pendiente
CP-06	Preguntas de práctica	Cuatro opciones	Pendiente
CP-07	Evaluación	Retroalimentación correcta	Pendiente
CP-08	Memoria	Mantiene contexto	Pendiente
CP-09	Fuera de especialidad	Redirección apropiada	Pendiente
CP-10	Incertidumbre	Reconoce limitaciones	Pendiente

Los estados posibles son: Pendiente, Aprobado y Rechazado.

5. Registro de resultados

Para cada prueba se recomienda documentar:

Identificador de la prueba.
Fecha de ejecución.
Pregunta realizada.
Respuesta generada.
Resultado obtenido.
Estado de aprobación.
Observaciones.
Mejoras propuestas.
6. Resultado esperado

Al finalizar las pruebas se debe contar con evidencia de que el asistente cumple las instrucciones del prompt y puede desempeñar correctamente su función como tutor educativo especializado.

Las pruebas deben ejecutarse sobre la aplicación real y no únicamente sobre el prompt de manera aislada.