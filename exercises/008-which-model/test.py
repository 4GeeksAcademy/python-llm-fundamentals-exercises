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


ANSWERS = {"A": "none", "B": "small", "C": "large", "D": "reasoning", "E": "none", "F": "small"}
QUESTIONS = {
    "A": "Is there an exact rule?",
    "B": "How difficult is each review, and how many are there?",
    "C": "How long is the text, and who is going to read the result?",
    "D": "Can you decide one shift without looking at the others?",
    "E": "Is there an exact rule?",
    "F": "How difficult is it, and how long can the customer wait?",
}


@pytest.mark.it("CHOICES should have the cheapest option that does each task well")
@pytest.mark.parametrize("task", list(ANSWERS))
def test_options(task):
    option = load("CHOICES")[task][0].strip().lower()
    assert option in ("none", "small", "large", "reasoning"), f"Task {task}: write none, small, large or reasoning"
    assert option == ANSWERS[task], f"Task {task} with '{option}': {QUESTIONS[task]}"


@pytest.mark.it("Each task should have its own reason, with at least 4 words")
def test_reasons():
    reasons = [reason.strip() for _, reason in load("CHOICES").values()]
    for task, reason in zip(ANSWERS, reasons):
        assert len(reason.split()) >= 4, f"Task {task}: explain the reason"
    assert len(set(reasons)) == len(reasons), "Two tasks have the same reason"
