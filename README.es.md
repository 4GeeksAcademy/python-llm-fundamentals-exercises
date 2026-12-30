<!-- hide -->

# 🐍 Fundamentos de LLM en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

Antes de poner un modelo de lenguaje dentro de un programa, mídelo: qué cuenta, cuánto cambia de opinión, qué olvida, cuánto cuesta y cómo falla.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Tokens: qué lee el modelo y qué cuenta el servicio |
| `003` | Temperatura: cuánto cambia una respuesta |
| `004` | Contexto: qué se pierde en una conversación larga |
| `005` | Coste: una llamada y un mes entero |
| `006-007` | Fallos: seis tipos de respuestas malas |
| `008` | Elegir el tipo de modelo, o ninguno |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, listas, diccionarios y leer archivos JSON.

**No necesitas clave.** Los ejercicios `002` y `003` usan respuestas de ejemplo. Si tienes una clave de 4Geeks, pueden usar un modelo real:

1. Copia `.env.example` a `.env` con `cp .env.example .env`
2. Escribe tu clave en `GEEKS_LLM_API_KEY` y el nombre de un modelo en `LLM_MODEL`. Tu perfil de 4Geeks muestra los dos en **Resources → LLM API Keys**

Cada ejecución usa 2 llamadas en `002` y 10 en `003`. Los tests nunca usan tu clave. Nunca subas `.env` a GitHub.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-llm-fundamentals-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock openai==3.76.1
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises.git
cd python-llm-fundamentals-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. Los demás archivos de la carpeta, como `llm.py` o los archivos `.json`: el material del ejercicio. No los cambies.
4. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/issues/new).
