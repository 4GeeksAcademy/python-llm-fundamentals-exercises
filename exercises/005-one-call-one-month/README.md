# `005` One Call, One Month

One call seems almost free. An assistant that works every day isn't one call.

This one receives 800 questions a day, 30 days a month. In each call, it sends 600 tokens and the model writes 150. The services charge **different** prices for what you send (`input`) and for what the model writes (`output`), and they give them in dollars **per million tokens**.

`prices.json` has three invented prices.

## 📝 Instructions:

1. In `PREDICTION`, write how many times more expensive one month with `Large` is than with `Small`.

2. Complete `call_cost(input_tokens, output_tokens, price)`. `price` is a dictionary with `input` and `output`.

3. Complete `month_cost(one_call, calls_per_day, days)`.

4. The program sends four times more tokens than it receives. In `COSTS_MORE`, write which part costs more, `"input"` or `"output"`.

## 📎 Expected result:

```text
Small  | $0.00014 | $3.24
Medium | $0.00108 | $25.92
Large  | $0.00540 | $129.60
```

## 💡 Hints:

+ A price "per million" means that you divide by 1,000,000 at the end.

+ For `COSTS_MORE`, calculate the two parts of the price of `Small`: 600 × 0.1 and 150 × 0.5. Then look at the rest.
