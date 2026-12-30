from llm import ask

LOCAL_COUNT = 19  # Both prompts have 19 tokens with the vocabulary o200k_base
PROMPTS = {
    "English": "Answer only with the word ok. The order arrived two days late and the box was open.",
    "Spanish": "Answer only with the word ok. El pedido llegó dos días tarde y la caja estaba abierta.",
}

# "local" or "service"
WHICH_ONE_YOU_PAY = "service"


def extra_tokens(local, service):
    return service - local


def extra_percent(local, service):
    return round(extra_tokens(local, service) / local * 100)


if __name__ == "__main__":
    for language, prompt in PROMPTS.items():
        reply = ask(prompt)
        service = reply.input_tokens
        print(
            f"{language} ({reply.source}): {LOCAL_COUNT} here, {service} in the service. "
            f"{extra_tokens(LOCAL_COUNT, service)} more, {extra_percent(LOCAL_COUNT, service)}%"
        )
