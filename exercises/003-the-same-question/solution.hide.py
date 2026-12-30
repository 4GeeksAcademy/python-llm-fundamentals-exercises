from llm import ask

PROMPT = "Invent a name for a coffee shop that is run by cats. Answer only with the name."

# How many different answers do you expect out of 5?
PREDICTION = {0: 1, 1: 5}

# Which temperature would you use, 0 or 1?
TEMPERATURES = {
    "Take the total out of an invoice": 0,
    "Propose ten slogans for a campaign": 1,
    "Say if a review is positive or negative": 0,
    "Write three different beginnings for a story": 1,
}


def count_different(answers):
    return len({answer.strip().rstrip(".").lower() for answer in answers})


if __name__ == "__main__":
    for temperature in (0, 1):
        replies = [ask(PROMPT, temperature=temperature) for _ in range(5)]
        different = count_different([reply.text for reply in replies])
        print(f"Temperature {temperature} ({replies[0].source}): {different} different answers")
        for reply in replies:
            print(f"- {reply.text.strip()}")
