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


PRICE = {"input": 2, "output": 10}


@pytest.mark.it("PREDICTION should be a number. It doesn't matter if it was wrong")
def test_prediction():
    assert isinstance(load("PREDICTION"), (int, float)), "Write your prediction, even if it was wrong"


@pytest.mark.it("call_cost should use the price of each part, per million tokens")
def test_call():
    call_cost = load("call_cost")
    assert call_cost(1_000_000, 0, PRICE) == pytest.approx(2), "One million input tokens cost the input price"
    assert call_cost(0, 1_000_000, PRICE) == pytest.approx(10), "One million output tokens cost the output price"
    assert call_cost(500, 200, PRICE) == pytest.approx(0.003)


@pytest.mark.it("month_cost should multiply the calls and the days")
def test_month():
    assert load("month_cost")(0.002, 100, 30) == pytest.approx(6)


@pytest.mark.it("COSTS_MORE should have the part that costs more in this assistant")
def test_part():
    assert load("COSTS_MORE") == "output", "Multiply each part by its price before you answer"
