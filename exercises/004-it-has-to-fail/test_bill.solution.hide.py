import pytest

from app import split_bill


def test_split_between_four():
    assert split_bill(50, 4) == 12.5


@pytest.mark.parametrize("people", [0, -1])
def test_without_people_is_rejected(people):
    with pytest.raises(ValueError, match="at least one person"):
        split_bill(50, people)


def test_negative_total_is_rejected():
    with pytest.raises(ValueError, match="cannot be negative"):
        split_bill(-10, 2)
