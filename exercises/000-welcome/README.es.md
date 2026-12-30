# `000` Te damos la bienvenida a Fundamentos de LLM

¡Nos entusiasma mucho tenerte aquí! 🎉

Vas a poner un modelo de lenguaje dentro de un programa. Antes, necesitas responder a algunas preguntas que parecen fáciles:

- ¿Cuánto cuesta una llamada?
- ¿Por qué responde algo distinto cada vez?
- ¿Por qué se olvidó de lo que le dije al principio?
- ¿Cómo puede una respuesta estar tan bien escrita y ser falsa?

Aquí no vas a leer las respuestas. Las vas a medir tú.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Tokens: qué lee el modelo y qué cuenta el servicio |
| `003` | Temperatura: cuánto cambia una respuesta |
| `004` | Contexto: qué se pierde en una conversación larga |
| `005` | Coste: una llamada y un mes entero |
| `006-007` | Fallos: seis tipos de respuestas malas |
| `008` | Elegir el tipo de modelo, o ninguno |

## Con modelo o sin él

Todos los ejercicios funcionan **sin clave**. En `002` y `003`, que preguntan a un modelo, el programa usa respuestas de ejemplo que hemos escrito para ti.

Si tienes una clave, puedes usar un modelo real en esos dos:

1. En tu perfil de 4Geeks, abre **Resources** y genera una clave en la tarjeta **LLM API Keys**. En la misma tarjeta, **View details** muestra los modelos que puedes usar. Elige uno de los pequeños.

2. En la terminal, en la carpeta principal de los ejercicios, copia el archivo de ejemplo:

   ```bash
   cp .env.example .env
   ```

3. Abre `.env` y escribe tu clave en `GEEKS_LLM_API_KEY` y el nombre del modelo en `LLM_MODEL`.

El programa siempre te dice de dónde sale una respuesta: `example` (ejemplo) o `your model` (tu modelo). Cada **Run** usa 2 llamadas en `002` y 10 en `003`. El botón **Test** nunca usa tu clave.

⚠️ La clave es tuya y gasta tu presupuesto. Solo vive en `.env`, que Git ignora. Nunca la escribas en el código, en una captura de pantalla ni en un chat.

## Cómo trabajar cada ejercicio

1. Lee las instrucciones. Si el ejercicio te pide una **predicción**, escríbela antes de ejecutar nada. Una predicción equivocada es el resultado más útil: te muestra algo que creías y que no era verdad.
2. Escribe tu respuesta en `app.py`.
3. Haz clic en **Run** para ejecutarlo.
4. Haz clic en **Test** y repite hasta que pasen todos los tests.

Escribe tú el código. Puedes usar IA para hacer preguntas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti.

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
