# `001` Your First Test

A cinema shows the length of each movie in minutes. The function already works. How would you know tomorrow, after somebody changes it, that it still works?

Until now, the tests of these exercises were already written. In this set, **you write them**.

| Movie | `total_minutes(hours, minutes)` returns |
| ----- | --------------------------------------- |
| 2 hours and 15 minutes | `135` |
| 0 hours and 45 minutes | `45` |

## 📝 Instructions:

1. Open `test_minutes.py` and write two tests, one for each row of the table.

2. Give each test a name that says what it checks, for example `test_movie_under_one_hour`.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/001-your-first-test/test_minutes.py
```

```text
2 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ A test is a function that starts with `test_` and has an `assert`:

  ```python
  def test_two_words():
      assert count_words("good morning") == 2
  ```

+ Write the result that you expect as a number. If you calculate it with the same formula as the function, the test will repeat its mistakes.
