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


@pytest.mark.it("PREDICTION should have one of the four names. It doesn't matter if it was wrong")
def test_prediction():
    assert load("PREDICTION") in ("English", "Spanish", "Code", "Emojis"), "Write your prediction, even if it was wrong"


@pytest.mark.it("measure should count the characters")
def test_characters():
    assert load("measure")("Two boxes", ["Two", " boxes"])["characters"] == 9


@pytest.mark.it("measure should count the words")
def test_words():
    assert load("measure")("One  big box", ["One", " ", " big", " box"])["words"] == 3


@pytest.mark.it("measure should count the tokens, and not the words")
def test_tokens():
    assert load("measure")("unbelievable!", ["un", "believ", "able", "!"])["tokens"] == 4
