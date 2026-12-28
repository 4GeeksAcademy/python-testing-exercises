import importlib.util
from pathlib import Path

import pytest


def username_problem(name):
    """Load the student's app.py and call the function."""
    spec = importlib.util.spec_from_file_location("student_app", Path(__file__).parent / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.username_problem(name)


def check(name, expected):
    result = username_problem(name)
    assert result == expected, f"username_problem({name!r}) should return {expected!r}, but it returned {result!r}"


@pytest.mark.it("Usernames with less than 4 characters should be too short")
@pytest.mark.parametrize("name", ["", "ana", "leo", "x", "1 b"])
def test_short(name):
    check(name, "too short")


@pytest.mark.it("Usernames with spaces should be rejected")
@pytest.mark.parametrize("name", ["ana maria", " marta", "pedro ", "7 lives"])
def test_spaces(name):
    check(name, "has spaces")


@pytest.mark.it("Usernames that start with a number should be rejected")
@pytest.mark.parametrize("name", ["92marta", "1234"])
def test_number(name):
    check(name, "starts with a number")


@pytest.mark.it("Good usernames should have no problem")
@pytest.mark.parametrize("name", ["marta_92", "luis", "Sofia", "r2d2"])
def test_good(name):
    check(name, None)


@pytest.mark.it("Values that are not texts should raise TypeError")
@pytest.mark.parametrize("name", [None, 1234, ["luis"]])
def test_type(name):
    with pytest.raises(TypeError, match="must be a text"):
        username_problem(name)
