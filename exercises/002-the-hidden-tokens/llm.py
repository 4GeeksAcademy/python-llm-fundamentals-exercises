"""Ask a language model. Don't change this file.

If the file .env has a key and a model, ask() calls that model.
If it doesn't, or if the call fails, ask() uses the example replies of replies.json.
"""

import json
import os
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).parent
REQUIRED = ("GEEKS_LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL")
_used = {}


@dataclass
class Reply:
    """The text of the model, the tokens that the service counted, and where it comes from."""

    text: str
    input_tokens: int
    output_tokens: int
    source: str


def _settings():
    """Read the first .env file that appears, from this folder to the main one."""
    for folder in (HERE, *HERE.parents[:2]):
        path = folder / ".env"
        if path.is_file():
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            pairs = (line.split("=", 1) for line in lines if "=" in line and not line.strip().startswith("#"))
            return {name.strip(): value.strip().strip("\"'") for name, value in pairs}
    return {}


def _example(prompt, temperature):
    """Return the next example reply for this prompt."""
    for row in json.loads((HERE / "replies.json").read_text(encoding="utf-8")):
        if row["prompt"] == prompt and row["temperature"] == temperature:
            turn = _used.get((prompt, temperature), 0)
            _used[prompt, temperature] = turn + 1
            text = row["texts"][turn % len(row["texts"])]
            return Reply(text, row["input_tokens"], row["output_tokens"], "example")
    raise SystemExit("There is no example reply for that prompt. Use the prompt of the exercise, or complete .env")


def ask(prompt, temperature=0):
    """Send one message to the model, or return an example reply."""
    settings = _settings()
    if os.getenv("LLM_EXAMPLES") or not settings.get("GEEKS_LLM_API_KEY"):
        return _example(prompt, temperature)
    missing = [name for name in REQUIRED if not settings.get(name)]
    if missing:
        print(f"(.env isn't complete: {', '.join(missing)}. Using an example reply)")
        return _example(prompt, temperature)
    try:
        from openai import OpenAI

        client = OpenAI(
            api_key=settings["GEEKS_LLM_API_KEY"], base_url=settings["LLM_BASE_URL"], timeout=60, max_retries=0
        )
        response = client.chat.completions.create(
            model=settings["LLM_MODEL"],
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}],
        )
    except Exception as error:  # The exercise continues without the model, and says why
        print(f"(The call failed: {type(error).__name__}. Using an example reply)")
        return _example(prompt, temperature)
    usage = response.usage
    return Reply(
        response.choices[0].message.content or "",
        usage.prompt_tokens if usage else 0,
        usage.completion_tokens if usage else 0,
        "your model",
    )
