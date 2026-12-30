# `002` The Hidden Tokens

You have counted the tokens on your computer. Now you send the prompt to a model, and the service also tells you how many it has counted. **They aren't the same.**

There are two reasons. The service adds tokens that you don't see, to separate the messages. And each family of models divides the text with its own vocabulary.

Your count is an estimate. The one of the service is the one that you pay.

## 📝 Instructions:

1. Complete `extra_tokens(local, service)`. It returns how many more tokens the service has counted.

2. Complete `extra_percent(local, service)`. It returns the same difference as a percentage of the local count, rounded to a whole number.

3. Run it. The program sends the same sentence in English and in Spanish with `ask()`, from `llm.py`. That file is already written.

4. In `WHICH_ONE_YOU_PAY`, write `"local"` or `"service"`.

## 📎 Expected result:

Without a key, with the example replies:

```text
English (example): 19 here, 26 in the service. 7 more, 37%
Spanish (example): 19 here, 27 in the service. 8 more, 42%
```

With your model, the numbers will be different.

## 💡 Hints:

+ A percentage is the difference divided by the local count, multiplied by 100. `round()` gives you the whole number.

+ In a short message, the hidden tokens are a big part. What happens with a text of 5,000 tokens?

+ Do you have a key? The page `000` explains how to use your model. Each run makes 2 calls.
