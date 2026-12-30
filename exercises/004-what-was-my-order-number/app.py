import json
from pathlib import Path

# With 200 tokens, will the model see the order number?
PREDICTION = None


def fit(messages, budget):
    return messages[:1]


conversation = json.loads((Path(__file__).parent / "conversation.json").read_text(encoding="utf-8"))
for budget in (200, 400):
    sent = fit(conversation, budget)
    used = sum(message["tokens"] for message in sent)
    known = any("5521" in message["content"] for message in sent)
    print(f"Budget {budget}: {len(sent)} messages, {used} tokens. Is the order number there? {known}")
