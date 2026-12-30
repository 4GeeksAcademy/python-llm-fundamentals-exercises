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


ANSWERS = {
    1: ("format drift", "is the number right? What did the question ask for?"),
    2: ("reasoning error", "does it have the correct data? Where does it go wrong?"),
    3: ("hallucination", "where does the warranty come from?"),
    4: ("refusal", "does it answer the question?"),
    5: ("truncation", "how does the answer end?"),
    6: ("stale knowledge", "was it ever true?"),
}
NAMES = {"hallucination", "truncation", "refusal", "format drift", "stale knowledge", "reasoning error"}


@pytest.mark.it("LABELS should have the right label for each answer")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_labels(number):
    label = load("LABELS").get(number, "")
    assert label in NAMES, f"Answer {number}: write one of the six labels, exactly as in the table"
    right, question = ANSWERS[number]
    assert label == right, f"Answer {number} isn't '{label}': {question}"
