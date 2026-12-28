# `003` One Test, Many Cases

The price of a ticket for the aquarium depends on the age:

| Age | Price |
| --- | ----- |
| 0 to 3 | `0` |
| 4 to 12 | `5` |
| 13 to 64 | `9` |
| 65 or more | `6` |

This table has six edges. Six tests that are almost the same are hard to read, so you'll write only one.

## 📝 Instructions:

1. In `test_tickets.py`, write one test with `@pytest.mark.parametrize` that receives `age` and `price`.

2. Give it at least six cases: the last age of each group and the first age of the next one.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/003-one-test-many-cases/test_tickets.py
```

```text
6 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ `parametrize` runs the same test once for each case:

  ```python
  @pytest.mark.parametrize("text, words", [("good morning", 2), ("hi", 1)])
  def test_count_words(text, words):
      assert count_words(text) == words
  ```

+ If a case fails, the others still run, and the terminal tells you which one failed.
