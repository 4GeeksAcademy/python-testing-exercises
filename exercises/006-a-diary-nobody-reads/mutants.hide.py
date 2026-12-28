"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "saving a second entry",
        '''\
def add_entry(path, text):
    with open(path, "w", encoding="utf-8") as file:
        file.write(text + "\\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []
''',
    ),
    (
        "the end of each line in the file",
        '''\
def add_entry(path, text):
    with open(path, "a", encoding="utf-8") as file:
        file.write(text)


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []
''',
    ),
    (
        "a diary that doesn't exist",
        '''\
def add_entry(path, text):
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return None
''',
    ),
    (
        "the lines that read_entries returns",
        '''\
def add_entry(path, text):
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        return []
''',
    ),
    (
        "the order of the entries",
        '''\
def add_entry(path, text):
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()[::-1]
    except FileNotFoundError:
        return []
''',
    ),
    (
        "which file it writes",
        '''\
def add_entry(path, text):
    with open("diary.txt", "a", encoding="utf-8") as file:
        file.write(text + "\\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []
''',
    ),
]
