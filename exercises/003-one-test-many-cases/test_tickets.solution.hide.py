import pytest

from app import ticket_price


@pytest.mark.parametrize(
    "age, price",
    [(3, 0), (4, 5), (12, 5), (13, 9), (64, 9), (65, 6)],
)
def test_ticket_price(age, price):
    assert ticket_price(age) == price
