from unittest.mock import patch

import pytest

from app import what_to_take


@pytest.mark.parametrize(
    "temperature, advice",
    [(9, "Take a coat"), (10, "Enjoy the day"), (29, "Enjoy the day"), (30, "Take water")],
)
def test_advice(temperature, advice):
    with patch("app.get_temperature", return_value=temperature):
        assert what_to_take("Lima") == advice


def test_service_is_down():
    with patch("app.get_temperature", side_effect=ConnectionError):
        assert what_to_take("Lima") == "No data"


def test_service_is_called_once_with_the_city():
    with patch("app.get_temperature", return_value=20) as fake:
        what_to_take("Lima")
    fake.assert_called_once_with("Lima")
