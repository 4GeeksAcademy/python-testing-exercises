"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the normal case",
        '''\
def split_bill(total, people):
    if people < 1:
        raise ValueError("there must be at least one person")
    if total < 0:
        raise ValueError("the total cannot be negative")
    return total // people
''',
    ),
    (
        "zero people",
        '''\
def split_bill(total, people):
    if people < 0:
        raise ValueError("there must be at least one person")
    if total < 0:
        raise ValueError("the total cannot be negative")
    return total / people
''',
    ),
    (
        "a negative number of people",
        '''\
def split_bill(total, people):
    if people == 0:
        raise ValueError("there must be at least one person")
    if total < 0:
        raise ValueError("the total cannot be negative")
    return total / people
''',
    ),
    (
        "a negative total",
        '''\
def split_bill(total, people):
    if people < 1:
        raise ValueError("there must be at least one person")
    if total < -1000:
        raise ValueError("the total cannot be negative")
    return total / people
''',
    ),
    (
        "the message when there are no people",
        '''\
def split_bill(total, people):
    if people < 1:
        raise ValueError("the total cannot be negative")
    if total < 0:
        raise ValueError("the total cannot be negative")
    return total / people
''',
    ),
    (
        "the message of the negative total",
        '''\
def split_bill(total, people):
    if people < 1:
        raise ValueError("there must be at least one person")
    if total < 0:
        raise ValueError("there must be at least one person")
    return total / people
''',
    ),
]
