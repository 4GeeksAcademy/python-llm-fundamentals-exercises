import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


def make(*tokens):
    """Create a conversation with these tokens. The first message is the system one."""
    return [
        {"role": "system" if number == 0 else "user", "tokens": size, "content": f"message {number}"}
        for number, size in enumerate(tokens)
    ]


def sent(tokens, budget):
    return [message["content"] for message in load("fit")(make(*tokens), budget)]


@pytest.mark.it("PREDICTION should be True or False. It doesn't matter if it was wrong")
def test_prediction():
    assert load("PREDICTION") in (True, False), "Write your prediction, even if it was wrong"


@pytest.mark.it("fit should return everything if it fits, in the original order")
def test_all():
    assert sent([10, 20, 30], 100) == ["message 0", "message 1", "message 2"]
    assert sent([10, 20, 30], 60) == ["message 0", "message 1", "message 2"], "60 tokens fit in a budget of 60"


@pytest.mark.it("fit should keep the system message and the most recent ones")
def test_recent():
    assert sent([10, 20, 20, 20], 50) == ["message 0", "message 2", "message 3"]


@pytest.mark.it("fit should count the tokens of the system message")
def test_system():
    assert sent([40, 20, 20], 60) == ["message 0", "message 2"]


@pytest.mark.it("fit should stop at the first message that doesn't fit")
def test_stop():
    assert sent([10, 5, 90, 5], 50) == ["message 0", "message 3"], "Message 1 fits, but there would be a hole before it"


@pytest.mark.it("fit shouldn't change the list that it receives")
def test_same():
    messages = make(10, 20, 30)
    load("fit")(messages, 40)
    assert messages == make(10, 20, 30)
