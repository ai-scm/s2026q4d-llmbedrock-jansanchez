# AWS GenAI Tutor

## 1. Introduccion

AWS GenAI Tutor es un prototipo de tutor conversacional para estudiantes que quieren aprender sobre inteligencia artificial generativa y servicios de AWS. La persona escribe una pregunta en una interfaz de chat y recibe una explicacion generada por un modelo fundacional accesible a traves de Amazon Bedrock.

El programa combina tres elementos: una interfaz sencilla para conversar, instrucciones que orientan el estilo y los temas del tutor, y un modelo de lenguaje que interpreta las preguntas y redacta las respuestas. Su proposito es servir como apoyo al estudio, no reemplazar la documentacion oficial ni garantizar que cada respuesta sea correcta.

## 2. Necesidad que busca atender

Aprender conceptos como los modelos de lenguaje (LLM), los embeddings, la ingenieria de prompts y la generacion aumentada por recuperacion (RAG) puede ser dificil cuando se estudian de forma aislada. Una persona puede necesitar reformular una duda, pedir un ejemplo relacionado con AWS o practicar lo aprendido con preguntas.

El proyecto busca reunir esas interacciones en un solo lugar: permite preguntar en lenguaje natural, recibir explicaciones en español y mantener el contexto de una conversacion mientras se estudia. Tambien busca ofrecer una forma inicial de experimentar con una aplicacion generativa conectada a un servicio real de AWS.

## 3. Objetivo educativo

El asistente esta orientado a explicar y relacionar temas de inteligencia artificial generativa, LLM, prompt engineering, RAG, embeddings y servicios de AWS. De acuerdo con las instrucciones del prompt, puede:

- Explicar conceptos usando definiciones, funcionamiento, ejemplos y aplicaciones en AWS.
- Adaptar el nivel de detalle y aclarar siglas tecnicas.
- Crear preguntas originales de practica de seleccion multiple, una a la vez, y explicar la respuesta despues del intento del estudiante.
- Usar los mensajes anteriores de la sesion para dar continuidad a la conversacion.

Las preguntas de practica se plantean como ejercicios educativos originales, no como preguntas oficiales de una certificacion. Actualmente hay una diferencia entre el texto de la interfaz, que menciona AWS Cloud Practitioner, y el prompt del asistente, que menciona AWS Certified AI Practitioner.

## 4. Solucion propuesta

En vez de programar una respuesta fija para cada pregunta, el proyecto envia el mensaje del estudiante y el contexto de la conversacion a un modelo fundacional. Un prompt de sistema establece el rol de tutor, los temas que debe cubrir, el idioma y las pautas pedagogicas. Amazon Bedrock proporciona el acceso al modelo; Streamlit presenta la conversacion.

Esto permite probar un flujo generativo de extremo a extremo con una arquitectura pequeña: no se administra un modelo propio ni se entrena uno desde cero. El resultado depende del modelo seleccionado, del prompt, del historial enviado y de los permisos y la configuracion de AWS.

## 5. Alcance y limites

La version actual es un chatbot con contexto conversacional. **No implementa RAG documental**: no carga documentos, no genera embeddings, no consulta una base vectorial ni recupera fuentes externas. Aunque el tutor puede explicar que es RAG, la aplicacion no utiliza esa arquitectura para fundamentar sus respuestas.

Las conversaciones y sus mensajes se guardan en SQLite, se pueden seleccionar desde la barra lateral y siguen disponibles tras reiniciar la aplicacion. El boton «Nueva conversacion» crea un chat nuevo sin borrar los anteriores. El proyecto no implementa autenticacion de usuarios: esta pensado para uso personal/local y todas las personas que accedan a la misma instancia pueden ver los chats guardados. Tampoco implementa una API REST independiente.

Como el contenido lo genera un modelo, sus respuestas pueden ser incompletas o incorrectas. Para estudiar o tomar decisiones tecnicas, contrasta la informacion importante con la documentacion oficial de AWS.

## 6. Como funciona

```text
Estudiante
    |
    v
Interfaz de chat (Streamlit)
    | pregunta + historial de la sesion
    v
Aplicacion Python + prompt del tutor
    | boto3 / Bedrock Runtime / Converse
    v
Amazon Bedrock -> modelo fundacional
    |
    v
Respuesta -> Streamlit -> estudiante
```

Cuando el estudiante envia una pregunta:

1. Streamlit la guarda en la conversacion seleccionada y la presenta en pantalla.
2. La aplicacion carga la configuracion y prepara el cliente de Bedrock. El cliente se reutiliza entre reruns de Streamlit.
3. El codigo combina las instrucciones del tutor con los mensajes del usuario y del asistente.
4. boto3 envia la solicitud a Bedrock Runtime usando la API `Converse`.
5. Bedrock devuelve el texto generado y Streamlit lo muestra en el chat.

La comunicacion con Bedrock se realiza desde el proceso Python de la aplicacion. No hay un servidor de API intermedio entre Streamlit y Bedrock. Si la llamada falla, la interfaz muestra el error recibido para ayudar a identificar el problema.

## Estructura del proyecto

```text
.
├── app/
│   ├── main.py           # Interfaz Streamlit e historial de chats
│   ├── chat_store.py     # Persistencia de conversaciones en SQLite
│   ├── bedrock_client.py # Cliente boto3 y llamada Converse
│   ├── config.py         # Variables de entorno y valores por defecto
│   └── prompts.py        # Instrucciones del tutor (prompt de sistema)
├── data/                 # Base SQLite local (generada al ejecutar)
├── documentacion_agente/
│   └── 05_documentacion_conceptual.md
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

Dependencias Python declaradas en `requirements.txt`: Streamlit, boto3 y python-dotenv.

## Conexion con Amazon Bedrock

### Que hace boto3

`app/bedrock_client.py` crea un cliente con `boto3.client("bedrock-runtime", region_name=...)`. Boto3 se encarga de firmar y enviar la solicitud al servicio de AWS usando las credenciales disponibles para el proceso. La aplicacion no contiene una pantalla para ingresar claves: obtiene las credenciales del entorno o del mecanismo de credenciales de AWS disponible donde se ejecuta.

La llamada usa la API `Converse` de Bedrock:

- `modelId`: el valor configurado en `MODEL_ID`.
- `system`: las instrucciones de `app/prompts.py`.
- `messages`: los mensajes del usuario y del asistente de la conversacion.
- `inferenceConfig`: `maxTokens` y `temperature`.

La respuesta se obtiene de `output.message.content[0].text`. Es una solicitud no streaming: la interfaz espera la respuesta completa antes de mostrarla.

### Requisitos en AWS

Para que una llamada funcione, verifica todos estos puntos:

1. La identidad de AWS usada por la aplicacion tiene credenciales validas.
2. `AWS_REGION` es la region donde esta disponible el modelo elegido.
3. `MODEL_ID` contiene el ID exacto de un modelo utilizable en esa cuenta y region.
4. La identidad tiene permiso para invocar el modelo (normalmente `bedrock:InvokeModel` para Converse).
5. La cuenta y el modelo cumplen los requisitos de acceso que muestre Amazon Bedrock en la consola de AWS.

El ID de ejemplo de `.env.example` es solo una referencia; la disponibilidad de modelos puede variar por cuenta y region. Consulta Amazon Bedrock para confirmar el ID y acceso actuales.

### Credenciales y seguridad

- Las credenciales IAM tradicionales usan `AWS_ACCESS_KEY_ID` y `AWS_SECRET_ACCESS_KEY`. Para credenciales temporales tambien se necesita `AWS_SESSION_TOKEN`.
- En una maquina local, boto3 tambien puede usar un perfil configurado por AWS CLI. En Docker Compose, el archivo `.env` se pasa al contenedor, pero el perfil local `~/.aws` no se monta automaticamente.
- `.env.example` incluye `AWS_BEARER_TOKEN_BEDROCK` como opcion para una API key de Amazon Bedrock. No es una clave de OpenAI o Anthropic. Sigue el metodo de autenticacion de AWS y usa versiones de boto3/botocore compatibles.
- No subas `.env`, claves ni tokens al repositorio. `.env` esta excluido por `.gitignore` y `.dockerignore`; Compose lo proporciona al contenedor mediante `env_file`.
- Las solicitudes contienen los mensajes del historial y se envian al modelo configurado. No introduzcas datos sensibles. Las llamadas al modelo pueden generar cargos en AWS.

## Configuracion

Desde la raiz del proyecto, crea `.env` a partir del ejemplo solo si aun no existe:

```bash
cp .env.example .env
```

Edita `.env` localmente. No pegues sus valores en incidencias, chats o capturas.

| Variable | Requerida | Uso |
| --- | --- | --- |
| `MODEL_ID` | Si | ID exacto del modelo fundacional de Bedrock. Si falta, la aplicacion muestra un error al intentar crear el cliente. |
| `AWS_REGION` | No | Region de Bedrock. Por defecto: `us-east-1`. |
| `AWS_ACCESS_KEY_ID` | Segun autenticacion | Access key IAM, si se usa ese metodo. |
| `AWS_SECRET_ACCESS_KEY` | Segun autenticacion | Secret correspondiente a la access key IAM. |
| `AWS_SESSION_TOKEN` | Segun autenticacion | Token adicional para credenciales temporales. |
| `AWS_BEARER_TOKEN_BEDROCK` | No | API key de Bedrock, si se configura y la version del SDK la admite. |
| `MAX_TOKENS` | No | Maximo de tokens de salida. Por defecto: `1024`. |
| `TEMPERATURE` | No | Parametro de generacion. Por defecto: `0.3`. |

No uses simultaneamente metodos de autenticacion sin consultar la configuracion recomendada por AWS para tu cuenta. Mantén `MODEL_ID` y `AWS_REGION` coherentes.

## Ejecutar con Docker Compose

Requiere Docker y Docker Compose. Con `.env` preparado:

```bash
docker compose up --build
```

Abre <http://localhost:8501>. El servicio expone el puerto `8501`; el `Dockerfile` instala dependencias, copia el proyecto y establece `PYTHONPATH=/app` para que Streamlit pueda importar el paquete `app`.

Para comprobar que el servidor web responde, abre otra terminal y ejecuta:

```bash
curl -f http://localhost:8501/_stcore/health
```

Este endpoint solo comprueba la salud de Streamlit; **no verifica credenciales ni conectividad con Bedrock**. Para cerrar el servicio, pulsa `Ctrl+C` y ejecuta:

```bash
docker compose down
```

El mapeo actual de puertos en `docker-compose.yml` es `8501:8501`, que puede publicar el servicio en todas las interfaces de red del equipo. Para desarrollo, utiliza `localhost` y no compartas una URL externa; esta aplicacion no implementa autenticacion para usuarios.

Docker Compose conserva la base de datos en el volumen `chat_data`, incluso si se recrea el contenedor. `docker compose down -v` elimina ese volumen y los chats guardados.

## Ejecutar localmente

Desde la raiz del repositorio, crea y activa un entorno virtual e instala las dependencias:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Inicia Streamlit con la raiz del proyecto en la ruta de importacion:

```bash
PYTHONPATH=. streamlit run app/main.py
```

No ejecutes `python app/main.py`: el codigo importa modulos como `app.bedrock_client`, y ejecutar el archivo directamente puede causar `ModuleNotFoundError: No module named 'app'`.

## Probar credenciales y modelo

### 1. Comprobar credenciales IAM (opcional)

Esta comprobacion valida credenciales IAM con AWS STS. No prueba permisos de Bedrock y no sirve para validar por si sola una API key `AWS_BEARER_TOKEN_BEDROCK`.

Con el entorno virtual activado y desde la raiz:

```bash
PYTHONPATH=. python - <<'PY'
import os

import boto3
from dotenv import load_dotenv

load_dotenv()
region = os.getenv("AWS_REGION", "us-east-1")
boto3.client("sts", region_name=region).get_caller_identity()
print("AWS acepto las credenciales IAM.")
PY
```

### 2. Hacer una llamada real a Bedrock

Esta prueba usa la misma configuracion, cliente y API Converse que la aplicacion. Consume una invocacion del modelo y puede generar cargos:

```bash
PYTHONPATH=. python - <<'PY'
from app.bedrock_client import BedrockChat
from app.config import get_settings
from app.prompts import SYSTEM_PROMPT

chat = BedrockChat(get_settings(), SYSTEM_PROMPT)
answer = chat.reply([
    {"role": "user", "content": "Responde exactamente: conexion correcta"}
])
print(answer)
PY
```

Si esta prueba funciona, la autenticacion, la region, el ID del modelo y el permiso para invocarlo funcionan para esa llamada. Si falla, el mensaje de boto3/Bedrock ayuda a identificar que requisito revisar.

### 3. Probar desde la interfaz

Inicia Docker Compose o Streamlit local, escribe una pregunta y espera la respuesta. El cliente de Bedrock se crea al enviar el primer mensaje, asi que la interfaz puede cargar aunque falte `MODEL_ID` o falle la conexion. El endpoint de salud tampoco realiza una inferencia.

## Errores frecuentes

| Mensaje o sintoma | Que revisar |
| --- | --- |
| `ModuleNotFoundError: No module named 'app'` | Ejecuta Streamlit desde la raiz con `PYTHONPATH=.` localmente. En Docker, reconstruye la imagen si cambiaste el `Dockerfile`: `docker compose up --build`. |
| `Falta la variable de entorno MODEL_ID` | Configura `MODEL_ID` en `.env`; en Docker verifica que Compose use ese archivo. |
| `NoCredentialsError` | Boto3 no encontro credenciales IAM en el entorno, perfil o rol disponible. En Docker, recuerda que el perfil de tu equipo no se monta automaticamente. |
| `UnrecognizedClientException` o error de firma | Revisa que la access key, secret y, si aplica, session token correspondan y sigan vigentes. |
| `AccessDeniedException` | La identidad fue reconocida, pero no tiene permiso para invocar el modelo o no tiene acceso requerido. Revisa IAM y Bedrock. |
| `ValidationException` o `ResourceNotFoundException` | Comprueba `MODEL_ID`, la region, el formato de la solicitud y que el modelo este disponible para esa cuenta. |
| Streamlit carga, pero falla al enviar un mensaje | La salud del servidor web no equivale a una conexion correcta con Bedrock. Ejecuta la prueba de llamada real de la seccion anterior. |

## Componentes principales

- `app/main.py`: pagina Streamlit, seleccion y creacion de chats, y presentacion de errores.
- `app/chat_store.py`: guarda conversaciones y mensajes en `data/chats.sqlite3`.
- `app/config.py`: lectura de `.env` y variables del entorno. `MODEL_ID` es obligatorio; la region, el limite de tokens y la temperatura tienen valores por defecto.
- `app/bedrock_client.py`: crea el cliente de Bedrock Runtime con boto3 y transforma el historial al formato de Converse.
- `app/prompts.py`: define el rol, el alcance educativo, el idioma y las reglas de respuesta del tutor.
- `documentacion_agente/05_documentacion_conceptual.md`: material conceptual sobre GenAI, LLM, RAG y Bedrock.

La persistencia se verifica con pruebas automatizadas ejecutables mediante `python -m unittest discover -s tests`. La comprobacion del servidor, la prueba de credenciales IAM y la invocacion directa del modelo descritas arriba son verificaciones manuales distintas.
