"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the last free age",
        '''\
def ticket_price(age):
    if age < 3:
        return 0
    if age <= 12:
        return 5
    if age <= 64:
        return 9
    return 6
''',
    ),
    (
        "the first age of the children",
        '''\
def ticket_price(age):
    if age <= 4:
        return 0
    if age <= 12:
        return 5
    if age <= 64:
        return 9
    return 6
''',
    ),
    (
        "the last age of the children",
        '''\
def ticket_price(age):
    if age <= 3:
        return 0
    if age < 12:
        return 5
    if age <= 64:
        return 9
    return 6
''',
    ),
    (
        "the first age of the adults",
        '''\
def ticket_price(age):
    if age <= 3:
        return 0
    if age <= 13:
        return 5
    if age <= 64:
        return 9
    return 6
''',
    ),
    (
        "the last age of the adults",
        '''\
def ticket_price(age):
    if age <= 3:
        return 0
    if age <= 12:
        return 5
    if age < 64:
        return 9
    return 6
''',
    ),
    (
        "the first age of the seniors",
        '''\
def ticket_price(age):
    if age <= 3:
        return 0
    if age <= 12:
        return 5
    if age <= 65:
        return 9
    return 6
''',
    ),
]
