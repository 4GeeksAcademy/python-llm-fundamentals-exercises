<!-- hide -->

# 🐍 LLM Fundamentals at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded exercises

Before you put a language model inside a program, measure it: what it counts, how much it changes its mind, what it forgets, what it costs and how it fails.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Tokens: what the model reads, and what the service counts |
| `003` | Temperature: how much an answer changes |
| `004` | Context: what gets lost in a long conversation |
| `005` | Cost: one call, and a whole month |
| `006-007` | Failures: six types of wrong answers |
| `008` | Choose the type of model, or none |

- **Difficulty:** intermediate
- **Duration:** about 3 hours
- **Before you start:** you need functions, lists, dictionaries and to read JSON files.

**You don't need a key.** Exercises `002` and `003` use example replies. If you have a 4Geeks key, they can use a real model:

1. Copy `.env.example` to `.env` with `cp .env.example .env`
2. Write your key in `GEEKS_LLM_API_KEY` and the name of a model in `LLM_MODEL`. Your 4Geeks profile shows both in **Resources → LLM API Keys**

Each run uses 2 calls in `002` and 10 in `003`. The tests never use your key. Never upload `.env` to GitHub.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-llm-fundamentals-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock openai==3.76.1
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises.git
cd python-llm-fundamentals-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the starter code. You write your answer here.
3. The other files of the folder, such as `llm.py` or the `.json` files: the material of the exercise. Don't change them.
4. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-llm-fundamentals-exercises/issues/new).
