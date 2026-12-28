"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the limit itself",
        '''\
def shipping_cost(total):
    if total > 50:
        return 0
    return 5
''',
    ),
    (
        "one cent below the limit",
        '''\
def shipping_cost(total):
    if total > 49:
        return 0
    return 5
''',
    ),
    (
        "small orders",
        '''\
def shipping_cost(total):
    if total >= 50:
        return 0
    return 0
''',
    ),
    (
        "big orders",
        '''\
def shipping_cost(total):
    if 50 <= total < 100:
        return 0
    return 5
''',
    ),
]
