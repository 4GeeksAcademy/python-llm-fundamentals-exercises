import importlib.util
import os
import sys
from pathlib import Path

import pytest

os.environ["LLM_EXAMPLES"] = "1"  # The tests never use your key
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


@pytest.mark.it("extra_tokens should return how many more tokens the service has counted")
def test_extra():
    assert load("extra_tokens")(19, 26) == 7
    assert load("extra_tokens")(100, 100) == 0


@pytest.mark.it("extra_percent should return the difference as a percentage of the local count")
def test_percent():
    assert load("extra_percent")(19, 26) == 37
    assert load("extra_percent")(5000, 5007) == 0
    assert load("extra_percent")(200, 250) == 25


@pytest.mark.it("extra_percent should return a whole number")
def test_whole():
    assert isinstance(load("extra_percent")(19, 26), int), "Use round() without a second value"


@pytest.mark.it("WHICH_ONE_YOU_PAY should have the right count")
def test_pay():
    assert load("WHICH_ONE_YOU_PAY") == "service", "Who sends you the bill?"
