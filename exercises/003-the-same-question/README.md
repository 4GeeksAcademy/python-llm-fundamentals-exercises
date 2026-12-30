# `003` The Same Question, Five Times

A model doesn't look for the answer: it chooses each token among several that are possible. The **temperature** says how much it can move away from the most probable one. With `0`, it almost always chooses the same. With `1`, it takes more risks.

## 📝 Instructions:

1. In `PREDICTION`, write how many **different** answers you expect out of 5 with temperature 0 and with temperature 1. For example, `{0: 3, 1: 3}`.

2. Complete `count_different(answers)`. It returns how many different answers there are. `"Purrista"`, `"purrista "` and `"Purrista."` are the same name: ignore the capital letters, the spaces around it and the final period.

3. Run it. The program asks the same question 5 times with each temperature.

4. In `TEMPERATURES`, choose `0` or `1` for each task.

## 📎 Expected result:

Without a key, with the example replies:

```text
Temperature 0 (example): 2 different answers
Temperature 1 (example): 5 different answers
```

With your model, the numbers will be different.

## 💡 Hints:

+ A `set` doesn't keep repeated values. Clean each answer before you add it.

+ `strip()` removes the spaces around a text, and `rstrip(".")`, the periods at the end. The order matters.

+ With temperature 0 there can also be more than one answer: it reduces the changes, but it doesn't promise that they disappear.

+ Do you have a key? Each run makes 10 calls. If you see an error that mentions the temperature, your model doesn't let you change it: choose another one from your list.
