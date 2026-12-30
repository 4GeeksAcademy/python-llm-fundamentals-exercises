# `000` Welcome to LLM Fundamentals

We are very excited to have you here! 🎉

You're going to put a language model inside a program. Before you do it, you need to answer some questions that seem easy:

- How much does a call cost?
- Why does it answer something different each time?
- Why did it forget what I told it at the beginning?
- How can an answer be so well written, and be wrong?

You won't read the answers here. You'll measure them yourself.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Tokens: what the model reads, and what the service counts |
| `003` | Temperature: how much an answer changes |
| `004` | Context: what gets lost in a long conversation |
| `005` | Cost: one call, and a whole month |
| `006-007` | Failures: six types of wrong answers |
| `008` | Choose the type of model, or none |

## With a model or without it

All the exercises work **without a key**. In `002` and `003`, which ask a model, the program uses example replies that we wrote for you.

If you have a key, you can use a real model in those two:

1. In your 4Geeks profile, open **Resources** and generate a key in the **LLM API Keys** card. In the same card, **View details** shows the models that you can use. Choose one of the small ones.

2. In the terminal, in the main folder of the exercises, copy the example file:

   ```bash
   cp .env.example .env
   ```

3. Open `.env`, and write your key in `GEEKS_LLM_API_KEY` and the name of the model in `LLM_MODEL`.

The program always tells you where a reply comes from: `example` or `your model`. Each **Run** uses 2 calls in `002` and 10 calls in `003`. The **Test** button never uses your key.

⚠️ The key is yours, and it spends your budget. It only lives in `.env`, which Git ignores. Never write it in the code, in a screenshot or in a chat.

## How to work on each exercise

1. Read the instructions. If the exercise asks you for a **prediction**, write it before you run anything. A wrong prediction is the most useful result: it shows you something that you believed and that wasn't true.
2. Write your answer in `app.py`.
3. Click **Run** to execute it.
4. Click **Test** and iterate until every test passes.

Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you.

Click **Next →** in the top right corner when you are ready.
