import random
import time


def get_temperature(city):
    """Simulates the real service: slow, paid and different each time."""
    time.sleep(1)
    return random.randint(-5, 40)


def what_to_take(city):
    try:
        temperature = get_temperature(city)
    except ConnectionError:
        return "No data"
    if temperature < 10:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"

if __name__ == "__main__":
    print(what_to_take("Lima"))
