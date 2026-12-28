# `006` A Diary Nobody Reads

Your app keeps a diary in a file:

| Function | What it does |
| -------- | ------------ |
| `add_entry(path, text)` | Adds one line at the end of the file. If the file doesn't exist, it creates it |
| `read_entries(path)` | Returns a list with the lines, or `[]` if the file doesn't exist |

If your tests write in the real diary, one day they'll destroy it. They need their own folder.

## 📝 Instructions:

1. In `test_diary.py`, write at least three tests with `tmp_path`: read a diary that doesn't exist, save one entry, and save two entries in order.

2. In one of them, check the content of the file directly, without `read_entries`.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/006-a-diary-nobody-reads/test_diary.py
```

```text
4 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ `tmp_path` is a fixture that `pytest` already has. It gives each test an empty folder:

  ```python
  def test_save_name(tmp_path):
      path = tmp_path / "name.txt"
      save_name(path, "Ana")
      assert path.read_text(encoding="utf-8") == "Ana"
  ```

+ If you only check with `read_entries`, two bugs can hide each other: one when writing and one when reading.
