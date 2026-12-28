from app import total_minutes


def test_movie_with_hours_and_minutes():
    assert total_minutes(2, 15) == 135


def test_movie_under_one_hour():
    assert total_minutes(0, 45) == 45
