import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


FRIDAY = ["Ana", "Luis", "Ana", "Eva", "Eva"]
SATURDAY = ["Eva", "Tom", "Tom"]


def check(name, friday, saturday, expected):
    result = get_function(name)(list(friday), list(saturday))
    assert result is not None, f"{name} returned None. Did you forget the return statement?"
    assert isinstance(result, set), f"{name} should return a set, but it returned a {type(result).__name__}"
    assert result == expected, f"{name}({friday}, {saturday}) should have {expected or 'no names'}, but it has {result or 'no names'}"


@pytest.mark.it("both_days should return the people who came on both days")
def test_both_days():
    check("both_days", FRIDAY, SATURDAY, {"Eva"})


@pytest.mark.it("only_friday should return the people who came on Friday but not on Saturday")
def test_only_friday():
    check("only_friday", FRIDAY, SATURDAY, {"Ana", "Luis"})


@pytest.mark.it("everyone should return the people who came on at least one day")
def test_everyone():
    check("everyone", FRIDAY, SATURDAY, {"Ana", "Luis", "Eva", "Tom"})


@pytest.mark.it("The functions should work when nobody came on both days")
def test_nobody_in_common():
    check("both_days", ["Ana"], ["Tom"], set())
    check("only_friday", ["Ana"], ["Tom"], {"Ana"})


@pytest.mark.it("The functions should work when one day is empty")
def test_empty_day():
    check("both_days", [], ["Tom"], set())
    check("only_friday", [], ["Tom"], set())
    check("everyone", [], ["Tom"], {"Tom"})
