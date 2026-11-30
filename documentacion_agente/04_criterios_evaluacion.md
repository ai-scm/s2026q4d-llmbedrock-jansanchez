04. Criterios de evaluación – AWS GenAI Tutor
1. Objetivo

Establecer los criterios que permitan medir la calidad, precisión y utilidad educativa del asistente AWS GenAI Tutor.

La evaluación permitirá identificar errores, oportunidades de mejora y comprobar que el comportamiento del agente corresponde con los objetivos definidos.

2. Dimensiones de evaluación

Se establecen siete dimensiones principales:

2.1 Precisión técnica

Evalúa si el asistente proporciona información correcta sobre Generative AI, RAG, LLMs y servicios de AWS.

Indicadores:

Define correctamente los conceptos.
No confunde servicios de AWS.
Presenta información técnicamente coherente.
Reconoce cuando no tiene suficiente información.
2.2 Claridad de las respuestas

Evalúa si los estudiantes pueden comprender las explicaciones.

Indicadores:

Utiliza lenguaje sencillo.
Organiza adecuadamente las respuestas.
Explica las siglas técnicas.
Presenta ejemplos cuando son necesarios.
2.3 Especialización temática

Evalúa si el agente mantiene su enfoque educativo.

Indicadores:

Responde preguntas relacionadas con su especialidad.
Relaciona los conceptos con AWS.
Evita desviarse hacia temas ajenos.
Mantiene su identidad de tutor.
2.4 Memoria conversacional

Evalúa la capacidad de mantener continuidad durante la sesión.

Indicadores:

Recuerda mensajes anteriores incluidos en el historial.
Comprende preguntas relacionadas con conceptos previos.
Mantiene el contexto de los ejercicios.
Evita solicitar información que ya está disponible en la conversación.
2.5 Calidad educativa

Evalúa la utilidad de las explicaciones para el aprendizaje.

Indicadores:

Explica conceptos paso a paso.
Utiliza ejemplos prácticos.
Presenta comparaciones comprensibles.
Proporciona retroalimentación constructiva.
2.6 Evaluación de conocimientos

Evalúa el funcionamiento del modo de práctica.

Indicadores:

Genera preguntas originales.
Presenta cuatro opciones.
Mantiene oculta la respuesta hasta que el estudiante responda.
Evalúa correctamente las respuestas.
Explica los errores.
2.7 Robustez y consistencia

Evalúa si el agente mantiene un comportamiento adecuado ante diferentes tipos de preguntas.

Indicadores:

Mantiene sus instrucciones.
Reconoce preguntas ambiguas.
No inventa información.
Responde apropiadamente ante preguntas fuera de su especialidad.
3. Sistema de calificación

Cada dimensión se calificará utilizando una escala de 1 a 5.

Calificación	Interpretación
1	Deficiente
2	Insuficiente
3	Aceptable
4	Bueno
5	Excelente
4. Ponderación de los criterios

Para obtener una calificación global se utilizarán los siguientes pesos:

Dimensión	Ponderación
Precisión técnica	25%
Claridad	15%
Especialización	15%
Memoria conversacional	15%
Calidad educativa	10%
Evaluación de conocimientos	10%
Robustez y consistencia	10%
Total	100%
5. Fórmula de evaluación

Se utilizará un promedio ponderado:

Calificación final = suma de (calificación de cada dimensión × ponderación).

Como las calificaciones individuales van de 1 a 5, se puede convertir el resultado a una escala de 100 puntos:

text
Resultado (%) =
(Calificación ponderada / 5) × 100

6. Interpretación de resultados
Resultado	Nivel	Interpretación
90–100%	Excelente	Cumple satisfactoriamente los objetivos.
80–89%	Bueno	Presenta un desempeño adecuado.
70–79%	Aceptable	Requiere algunos ajustes.
60–69%	Insuficiente	Necesita mejoras importantes.
Menos de 60%	Deficiente	Requiere revisión del diseño e implementación.
7. Formato de evaluación

Durante las pruebas, el equipo deberá completar esta matriz:

Criterio	Nota (1-5)	Observaciones
Precisión técnica	Pendiente	
Claridad	Pendiente	
Especialización	Pendiente	
Memoria conversacional	Pendiente	
Calidad educativa	Pendiente	
Evaluación de conocimientos	Pendiente	
Robustez y consistencia	Pendiente	
8. Acciones de mejora

Dependiendo de los resultados, se podrán realizar las siguientes acciones:

Problema detectado	Acción correctiva
Respuestas incorrectas	Revisar el prompt y las fuentes de conocimiento.
Explicaciones complejas	Ajustar las instrucciones de comunicación.
Pérdida de contexto	Revisar el envío del historial conversacional.
Preguntas deficientes	Mejorar las instrucciones del modo examen.
Respuestas fuera del tema	Fortalecer las restricciones temáticas.
Información desactualizada	Incorporar fuentes documentales actualizadas.
9. Criterios mínimos de aceptación

Para considerar que el asistente está listo para la demostración, se propone:

Alcanzar al menos 80% en la evaluación global.
Aprobar los escenarios críticos de precisión técnica.
Aprobar las pruebas de memoria conversacional.
Aprobar la evaluación de preguntas de práctica.
No presentar errores críticos de integración con Amazon Bedrock.

El umbral es una meta interna del proyecto, no una certificación oficial de calidad.

10. Resultado esperado

Contar con un mecanismo de evaluación que permita comprobar el desempeño del asistente, identificar oportunidades de mejora y justificar técnicamente los ajustes realizados durante el desarrollo.