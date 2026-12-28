import pytest

from app import parking_fee


@pytest.mark.parametrize(
    "minutes, fee",
    [(0, 0), (30, 0), (31, 2), (60, 2), (61, 4), (420, 14), (421, 15), (480, 15), (1000, 15)],
)
def test_fee(minutes, fee):
    assert parking_fee(minutes) == fee


@pytest.mark.parametrize("minutes", [5, 90])
def test_lost_ticket(minutes):
    assert parking_fee(minutes, lost_ticket=True) == 20


def test_negative_minutes_are_rejected():
    with pytest.raises(ValueError):
        parking_fee(-1)
