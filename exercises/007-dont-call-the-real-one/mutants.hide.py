"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the limit of the cold",
        '''\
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
    if temperature <= 10:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "the last cold temperature",
        '''\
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
    if temperature < 9:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "the limit of the heat",
        '''\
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
    if temperature <= 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "the last pleasant temperature",
        '''\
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
    if temperature < 29:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "a service that doesn't work",
        '''\
import random
import time


def get_temperature(city):
    """Simulates the real service: slow, paid and different each time."""
    time.sleep(1)
    return random.randint(-5, 40)


def what_to_take(city):
    try:
        temperature = get_temperature(city)
    except KeyError:
        return "No data"
    if temperature < 10:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "the city that the service receives",
        '''\
import random
import time


def get_temperature(city):
    """Simulates the real service: slow, paid and different each time."""
    time.sleep(1)
    return random.randint(-5, 40)


def what_to_take(city):
    try:
        temperature = get_temperature("Madrid")
    except ConnectionError:
        return "No data"
    if temperature < 10:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
    (
        "how many times it calls the service",
        '''\
import random
import time


def get_temperature(city):
    """Simulates the real service: slow, paid and different each time."""
    time.sleep(1)
    return random.randint(-5, 40)


def what_to_take(city):
    try:
        get_temperature(city)
        temperature = get_temperature(city)
    except ConnectionError:
        return "No data"
    if temperature < 10:
        return "Take a coat"
    if temperature < 30:
        return "Enjoy the day"
    return "Take water"
''',
    ),
]
