import pytest

from app import add_product, count_units, remove_product


@pytest.fixture
def cart():
    return {"milk": 2, "bread": 1}


def test_add_new_product(cart):
    add_product(cart, "eggs", 6)
    assert cart == {"milk": 2, "bread": 1, "eggs": 6}


def test_add_units_of_a_product_in_the_cart(cart):
    add_product(cart, "milk", 3)
    assert cart["milk"] == 5


def test_remove_product(cart):
    remove_product(cart, "milk")
    assert cart == {"bread": 1}


def test_remove_product_that_is_not_there(cart):
    remove_product(cart, "eggs")
    assert cart == {"milk": 2, "bread": 1}


def test_count_units(cart):
    assert count_units(cart) == 3
