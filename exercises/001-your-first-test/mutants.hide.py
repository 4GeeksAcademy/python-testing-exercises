"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "the hours",
        '''\
def total_minutes(hours, minutes):
    return hours * 100 + minutes
''',
    ),
    (
        "the minutes",
        '''\
def total_minutes(hours, minutes):
    return hours * 60
''',
    ),
    (
        "a movie of less than one hour",
        '''\
def total_minutes(hours, minutes):
    if hours == 0:
        return 0
    return hours * 60 + minutes
''',
    ),
]
