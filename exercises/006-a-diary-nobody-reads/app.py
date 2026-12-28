def add_entry(path, text):
    with open(path, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def read_entries(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    print(read_entries("diary.txt"))
