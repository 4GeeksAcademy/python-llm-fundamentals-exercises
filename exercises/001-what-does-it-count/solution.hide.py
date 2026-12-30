import json
from pathlib import Path

# "English", "Spanish", "Code" or "Emojis"
PREDICTION = "Emojis"


def measure(text, pieces):
    return {
        "characters": len(text),
        "words": len(text.split()),
        "tokens": len(pieces),
    }


for row in json.loads((Path(__file__).parent / "tokens.json").read_text(encoding="utf-8")):
    result = measure(row["text"], row["pieces"])
    print(
        f"{row['name']:<7} | {result['characters']} characters | "
        f"{result['words']:>2} words | {result['tokens']} tokens"
    )
print(f"Your prediction: {PREDICTION}")
