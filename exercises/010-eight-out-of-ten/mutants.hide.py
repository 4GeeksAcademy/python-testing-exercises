"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the last free minute",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes < 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
    (
        "the first minute that is paid",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 31:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
    (
        "exactly one hour",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = minutes // 60 + 1
    return min(hours * 2, 15)
''',
    ),
    (
        "the first minute of the second hour",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = max(1, round(minutes / 60))
    return min(hours * 2, 15)
''',
    ),
    (
        "a very long stay",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return hours * 2
''',
    ),
    (
        "the shortest stay that reaches the maximum",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    if hours > 8:
        return 15
    return hours * 2
''',
    ),
    (
        "a lost ticket",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 15
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
    (
        "a lost ticket after a few minutes",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket and minutes > 30:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
    (
        "negative minutes",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < -60:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
    (
        "zero minutes",
        '''\
import math


def parking_fee(minutes, lost_ticket=False):
    if minutes <= 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)
''',
    ),
]
