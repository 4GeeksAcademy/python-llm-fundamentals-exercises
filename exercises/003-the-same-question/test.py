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


@pytest.mark.it("PREDICTION should have a number from 1 to 5 for each temperature. It doesn't matter if it was wrong")
def test_prediction():
    prediction = load("PREDICTION")
    for temperature in (0, 1):
        assert prediction.get(temperature) in range(1, 6), f"Write your prediction for temperature {temperature}"


@pytest.mark.it("count_different should count each answer only once")
def test_different():
    assert load("count_different")(["Mocha", "Latte", "Mocha"]) == 2
    assert load("count_different")([]) == 0


@pytest.mark.it("count_different should ignore the capital letters, the spaces around and the final period")
def test_clean():
    assert load("count_different")(["Purrista", "purrista ", "Purrista."]) == 1
    assert load("count_different")(["Purrista. ", "Purrista"]) == 1, "Remove the spaces before you remove the period"


@pytest.mark.it("TEMPERATURES should have 0 when there is one right answer, and 1 when you want variety")
def test_temperatures():
    right = [0, 1, 0, 1]
    for (task, answer), expected in zip(load("TEMPERATURES").items(), right):
        assert answer == expected, f"'{task}': do you want the same answer each time, or different ideas?"
