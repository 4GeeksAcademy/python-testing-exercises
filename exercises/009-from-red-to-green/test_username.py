import pytest

from app import username_problem


def test_good_username_has_no_problem():
    assert username_problem("marta_92") is None


@pytest.mark.parametrize("name", ["", "ana"])
def test_short_username(name):
    assert username_problem(name) == "too short"


def test_four_characters_are_enough():
    assert username_problem("luis") is None


@pytest.mark.parametrize("name", ["ana maria", " marta"])
def test_username_with_spaces(name):
    assert username_problem(name) == "has spaces"


def test_username_that_starts_with_a_number():
    assert username_problem("92marta") == "starts with a number"


def test_first_problem_wins():
    assert username_problem("9 a") == "too short"


@pytest.mark.parametrize("name", [None, 1234])
def test_only_texts(name):
    with pytest.raises(TypeError, match="must be a text"):
        username_problem(name)
