# `004` What Was My Order Number?

A model doesn't remember anything. In each call, the program sends the whole conversation again. When it no longer fits, something has to stay out.

In `conversation.json`, a customer of a plant shop writes 4 messages. The last one is:

> "Great. What was my order number?"

Will the model know it? It depends on what your program sends.

## 📝 Instructions:

1. In `PREDICTION`, write `True` or `False`: with a budget of 200 tokens, will the model see the order number?

2. Complete `fit(messages, budget)`. Each message has its `tokens`. The function returns the messages that you send:
   - It **always** keeps the first one, the `system` message.
   - Then it adds the most recent ones, going back, while they fit.
   - It stops at the **first** one that doesn't fit, so the conversation has no holes.
   - It returns them in their original order.

## 📎 Expected result:

```text
Budget 200: 4 messages, 155 tokens. Is the order number there? False
Budget 400: 8 messages, 360 tokens. Is the order number there? True
```

## 💡 Hints:

+ Begin the sum with the tokens of the `system` message. It also uses the budget.

+ `reversed()` goes through a list from the end. Then you have to turn the result around again.

+ How would you avoid losing the order number? You could save it in the `system` message, or send a summary of the old messages.
