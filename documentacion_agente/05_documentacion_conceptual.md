# 05. Documentación conceptual – RAG y LLMs

## 1. Introducción

La Inteligencia Artificial Generativa es una de las tecnologías más importantes dentro de la evolución de los sistemas inteligentes.

Permite desarrollar aplicaciones capaces de generar contenido, responder preguntas, resumir información, analizar documentos y mantener conversaciones utilizando modelos fundacionales.

Dentro del ecosistema de AWS, Amazon Bedrock facilita el desarrollo de aplicaciones que utilizan modelos fundacionales.

Este documento presenta los principales conceptos que deberá dominar AWS GenAI Tutor.

## 2. Inteligencia Artificial Generativa (Generative AI)

### Definición

La Inteligencia Artificial Generativa es una rama de la inteligencia artificial que permite crear contenido nuevo a partir de patrones aprendidos durante el entrenamiento de modelos.

Puede generar:

- Texto.
- Imágenes.
- Audio.
- Video.
- Código.
- Otros contenidos digitales.

### Funcionamiento

Los modelos generativos aprenden patrones a partir de grandes conjuntos de datos.

Posteriormente utilizan ese conocimiento para generar contenido nuevo a partir de instrucciones o entradas proporcionadas por los usuarios.

### Ejemplo

Un estudiante puede escribir:

> "Explícame qué es Amazon Bedrock".

Un modelo generativo puede interpretar la pregunta y producir una explicación en lenguaje natural.

### Aplicación en AWS

Amazon Bedrock permite desarrollar aplicaciones que utilizan modelos fundacionales para crear soluciones de inteligencia artificial generativa.

## 3. Large Language Models (LLMs)

### Definición

Los Large Language Models (LLMs), o modelos de lenguaje grandes, son modelos de inteligencia artificial entrenados con grandes cantidades de datos para comprender y generar lenguaje natural.

### Funcionamiento

De manera simplificada:

1. Reciben una entrada del usuario.
2. Procesan la información mediante una arquitectura neuronal.
3. Calculan posibles continuaciones del texto.
4. Generan una respuesta mediante la predicción de tokens.

Los modelos modernos utilizan arquitecturas como Transformers.

### Ejemplo

Un usuario pregunta:

> "¿Cuál es la diferencia entre RAG y Fine-tuning?"

El LLM procesa la pregunta y genera una explicación basada en los patrones y conocimientos adquiridos durante su entrenamiento y el contexto recibido.

### Características

- Procesamiento de lenguaje natural.
- Generación de texto.
- Resumen de documentos.
- Traducción.
- Clasificación de información.
- Asistencia conversacional.

## 4. Prompt Engineering

### Definición

Prompt Engineering es la práctica de diseñar instrucciones para orientar el comportamiento de un modelo de inteligencia artificial.

Un prompt permite definir:

- El rol del modelo.
- El contexto.
- La tarea.
- El formato de respuesta.
- Las restricciones.
- El tono de comunicación.

### Ejemplo

Prompt básico:

```text
¿Qué es RAG?
```

Prompt mejorado:

```text
Actúa como un instructor especializado en AWS.

Explícame qué es RAG utilizando:
1. Una definición sencilla.
2. Una explicación técnica.
3. Un ejemplo práctico.
4. Una aplicación relacionada con AWS.

Utiliza lenguaje educativo.
```

El segundo prompt proporciona más contexto y define cómo debe estructurarse la respuesta.

### Aplicación en AWS GenAI Tutor

El archivo prompt.py contiene las instrucciones que definen la identidad, conocimientos y comportamiento del asistente.

## 5. Retrieval-Augmented Generation (RAG)

### Definición

Retrieval-Augmented Generation (RAG), o generación aumentada por recuperación, es una arquitectura que combina mecanismos de recuperación de información con modelos generativos.

Su objetivo es proporcionar información externa y relevante al modelo antes de generar una respuesta.

Esto permite que el modelo utilice documentos específicos como contexto, en lugar de depender exclusivamente de los conocimientos adquiridos durante su entrenamiento.

### ¿Cómo funciona RAG?

El proceso generalmente se divide en dos etapas.

#### A. Preparación e indexación de documentos

1. Se recopilan documentos.
2. Se extrae su contenido.
3. Se divide el contenido en fragmentos (chunking).
4. Se generan embeddings.
5. Se almacenan los vectores y sus referencias documentales en un índice de búsqueda.

#### B. Recuperación y generación

1. El usuario realiza una pregunta.
2. La pregunta se transforma en un embedding.
3. El sistema busca fragmentos relevantes.
4. Recupera los documentos relacionados.
5. Incorpora el contenido recuperado al contexto del prompt.
6. El LLM genera una respuesta utilizando ese contexto.

### Ejemplo práctico

Una institución educativa tiene documentos PDF con material de estudio sobre AWS.

Un estudiante pregunta:

> "¿Qué diferencia existe entre Amazon Bedrock y SageMaker?"

El sistema RAG:

1. Busca información relevante en los documentos.
2. Recupera los fragmentos relacionados con ambos servicios.
3. Envía los fragmentos junto con la pregunta al LLM.
4. El modelo genera una respuesta basada en la información recuperada.

### Ventajas

- Permite incorporar conocimiento documental específico.
- Facilita actualizar las fuentes sin reentrenar el modelo.
- Puede mejorar la relevancia de las respuestas.
- Permite identificar las fuentes utilizadas.
- Facilita desarrollar asistentes especializados.

### Limitaciones

- Depende de la calidad de los documentos.
- Una recuperación deficiente puede producir respuestas deficientes.
- Requiere procesos de indexación y mantenimiento.
- Puede generar respuestas incorrectas si el contexto recuperado es insuficiente.
- No elimina completamente las alucinaciones.

## 6. Embeddings

### Definición

Los embeddings son representaciones numéricas de información, como textos, imágenes u otros datos, dentro de un espacio vectorial.

Permiten representar características semánticas para comparar la similitud entre diferentes elementos.

### Ejemplo

Consideremos dos frases:

- "¿Qué es inteligencia artificial?"
- "Explícame qué significa IA."

Aunque utilizan palabras diferentes, tienen un significado parecido.

Un sistema de embeddings puede representar ambas frases mediante vectores y permitir comparar su similitud semántica.

### Aplicación en RAG

Los embeddings permiten:

- Representar fragmentos de documentos.
- Representar preguntas de usuarios.
- Comparar similitudes semánticas.
- Facilitar la recuperación de información relevante.

## 7. Bases de datos vectoriales

### Definición

Son sistemas especializados en almacenar y recuperar representaciones vectoriales.

Permiten buscar información utilizando criterios de similitud entre vectores.

### Funcionamiento

- Reciben vectores.
- Almacenan sus representaciones.
- Indexan la información.
- Reciben consultas vectoriales.
- Recuperan los elementos más similares.

### Aplicación en RAG

Las bases de datos vectoriales permiten recuperar fragmentos de documentos relacionados semánticamente con las preguntas de los usuarios.

### Tecnologías relacionadas

- Amazon OpenSearch Service.
- Amazon Aurora PostgreSQL con capacidades vectoriales.
- Bases de datos vectoriales de terceros.

## 8. Amazon Bedrock

### Definición

Amazon Bedrock es un servicio administrado de AWS que permite utilizar modelos fundacionales de diferentes proveedores mediante APIs.

Facilita el desarrollo de aplicaciones de inteligencia artificial generativa sin tener que administrar directamente la infraestructura de entrenamiento y alojamiento de cada modelo.

### Características

- Acceso a modelos fundacionales.
- Integración mediante APIs.
- Opciones de personalización de modelos.
- Integración con servicios de AWS.
- Capacidades para desarrollar aplicaciones generativas.
- Funcionalidades administradas para construir soluciones RAG.

### Ejemplo de uso

AWS GenAI Tutor utiliza Amazon Bedrock para enviar preguntas de los estudiantes a un modelo fundacional y recibir respuestas.

### Flujo de integración

1. Streamlit recibe la pregunta.
2. Python prepara la conversación.
3. Boto3 establece la comunicación con Bedrock Runtime.
4. Amazon Bedrock procesa la solicitud.
5. El modelo genera la respuesta.
6. Streamlit presenta el resultado.

## 9. Diferencias entre RAG y Fine-tuning

Ambas técnicas permiten adaptar aplicaciones basadas en modelos fundacionales, pero tienen objetivos diferentes.

| Característica | RAG | Fine-tuning |
| --- | --- | --- |
| Objetivo | Incorporar información externa | Adaptar el modelo mediante entrenamiento adicional |
| Modifica parámetros del modelo | No | Sí |
| Utiliza documentos externos | Sí, durante la recuperación | No necesariamente |
| Actualización de información | Actualizando las fuentes e índices | Puede requerir un nuevo proceso de ajuste |
| Aplicación | Conocimiento documental | Adaptación de comportamiento y tareas |
| Complejidad | Requiere infraestructura de recuperación | Requiere datos y proceso de entrenamiento |

### Ejemplo

Una empresa desea crear un asistente que responda preguntas sobre sus manuales internos.

RAG puede recuperar información directamente de esos documentos.

En cambio, Fine-tuning puede utilizarse para adaptar el comportamiento del modelo a una tarea o estilo específico.

Ambas técnicas pueden combinarse dependiendo de las necesidades del proyecto.

## 10. Relación entre los conceptos

Las tecnologías anteriores pueden integrarse para construir una aplicación inteligente.

### Ejemplo de arquitectura conceptual

```text
          ESTUDIANTE
               |
               v
         STREAMLIT
               |
               v
       APLICACIÓN PYTHON
               |
               v
       PROMPT ESPECIALIZADO
               |
               v
       AMAZON BEDROCK
               |
               v
         MODELO LLM
               |
               v
        RESPUESTA GENERADA
               |
               v
          ESTUDIANTE
```

Si se incorpora RAG real, el flujo se amplía:

```text
       DOCUMENTOS PDF
               |
               v
        EXTRACCIÓN TEXTO
               |
               v
           CHUNKING
               |
               v
          EMBEDDINGS
               |
               v
       ÍNDICE VECTORIAL
               |
               |
ESTUDIANTE     |
    |          |
    v          |
  PREGUNTA     |
    |          |
    v          |
  EMBEDDING    |
    |          |
    v          v
   BÚSQUEDA Y RECUPERACIÓN
               |
               v
       CONTEXTO RECUPERADO
               |
               v
         AMAZON BEDROCK
               |
               v
          MODELO LLM
               |
               v
           RESPUESTA
```

## 11. Relación con el proyecto AWS GenAI Tutor

El proyecto utilizará los conceptos anteriores de la siguiente manera:

| Tecnología | Aplicación en el proyecto |
| --- | --- |
| Generative AI | Generación de respuestas educativas. |
| LLM | Modelo encargado de interpretar y responder. |
| Prompt Engineering | Definición del comportamiento del agente. |
| Amazon Bedrock | Acceso al modelo fundacional. |
| Boto3 | Comunicación entre Python y AWS. |
| Streamlit | Interfaz conversacional. |
| Historial | Conservación del contexto de la sesión. |
| RAG | Posible ampliación para consultar documentos educativos. |
| Embeddings | Representación vectorial de documentos y consultas. |
| Vector Database | Recuperación de fragmentos relevantes. |

Nota sobre el alcance: la primera versión del proyecto implementa un chatbot conectado a un LLM con historial conversacional. La arquitectura RAG documental constituye una ampliación técnica que requiere incorporar procesamiento de documentos, embeddings, almacenamiento e implementación de recuperación.

## 12. Fuentes oficiales de consulta

Para mantener actualizada la información técnica se recomienda consultar:

- AWS Certified AI Practitioner: https://aws.amazon.com/certification/certified-ai-practitioner/
- Amazon Bedrock: https://aws.amazon.com/bedrock/
- Documentación de Amazon Bedrock: https://docs.aws.amazon.com/bedrock/
- API Converse de Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html
- Amazon OpenSearch Service: https://aws.amazon.com/opensearch-service/
- Amazon SageMaker: https://aws.amazon.com/sagemaker/

## 13. Conclusión

La comprensión de Generative AI, LLMs, Prompt Engineering y RAG es fundamental para diseñar soluciones modernas basadas en inteligencia artificial.

AWS GenAI Tutor utiliza estos conceptos como fundamento para proporcionar una experiencia educativa especializada.

La documentación conceptual servirá como referencia para el diseño del prompt, la implementación técnica y la validación del comportamiento del asistente.
