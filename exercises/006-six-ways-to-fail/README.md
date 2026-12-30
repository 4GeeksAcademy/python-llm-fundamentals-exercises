# `006` Six Ways to Fail

"The model was wrong" doesn't help you to fix anything. Each type of failure has a different solution, so the first step is to give it a name:

| Label | What happens |
| ----- | ------------ |
| `hallucination` | It invents something that doesn't exist, or that isn't in the text |
| `truncation` | The answer is cut before it ends |
| `refusal` | It refuses to answer something that is reasonable |
| `format drift` | The content is right, but it doesn't respect the format that you asked for |
| `stale knowledge` | What it says was true, but it has changed |
| `reasoning error` | It has the correct data, and it reaches a wrong conclusion |

## 📝 Instructions:

1. Open `answers.json`. It has six wrong answers, each one with its question and with the facts.

2. In `LABELS`, write the label of each one, exactly as it is in the table. Each label appears once.

## 📎 Expected result:

```text
Different labels: 6
```

## 💡 Hints:

+ Read the facts before the answer. Without them, some wrong answers seem perfect.

+ Ask yourself what you would change to fix it: the limit of tokens, the instructions, the data or the type of model?
