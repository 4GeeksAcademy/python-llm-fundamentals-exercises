import json
from pathlib import Path

# With 200 tokens, will the model see the order number?
PREDICTION = False


def fit(messages, budget):
    system, *others = messages
    used = system["tokens"]
    kept = []
    for message in reversed(others):
        if used + message["tokens"] > budget:
            break
        used += message["tokens"]
        kept.append(message)
    return [system, *reversed(kept)]


conversation = json.loads((Path(__file__).parent / "conversation.json").read_text(encoding="utf-8"))
for budget in (200, 400):
    sent = fit(conversation, budget)
    used = sum(message["tokens"] for message in sent)
    known = any("5521" in message["content"] for message in sent)
    print(f"Budget {budget}: {len(sent)} messages, {used} tokens. Is the order number there? {known}")
