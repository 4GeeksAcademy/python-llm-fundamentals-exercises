import json
from pathlib import Path

INPUT_TOKENS = 600
OUTPUT_TOKENS = 150
CALLS_PER_DAY = 800
DAYS = 30

# How many times more expensive is Large than Small?
PREDICTION = 40

# "input" or "output"
COSTS_MORE = "output"


def call_cost(input_tokens, output_tokens, price):
    return (input_tokens * price["input"] + output_tokens * price["output"]) / 1_000_000


def month_cost(one_call, calls_per_day, days):
    return one_call * calls_per_day * days


for price in json.loads((Path(__file__).parent / "prices.json").read_text(encoding="utf-8")):
    one = call_cost(INPUT_TOKENS, OUTPUT_TOKENS, price)
    print(f"{price['model']:<6} | ${one:.5f} | ${month_cost(one, CALLS_PER_DAY, DAYS):.2f}")
