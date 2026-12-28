# `004` It Has to Fail

An app splits the bill of a dinner. Some values make no sense, and the function must reject them:

| `split_bill(total, people)` | Result |
| --------------------------- | ------ |
| `split_bill(50, 4)` | `12.5` |
| Fewer than 1 person | `ValueError` with the message `there must be at least one person` |
| A total below 0 | `ValueError` with the message `the total cannot be negative` |

A function that accepts everything is as dangerous as one that calculates badly.

## 📝 Instructions:

1. In `test_bill.py`, write a test for the normal case.

2. Write tests that check that these values are rejected: 0 people, -1 people and a negative total. Check the message too.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/004-it-has-to-fail/test_bill.py
```

```text
4 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ This test passes only if the error appears, and if its message contains that text:

  ```python
  def test_empty_text_is_rejected():
      with pytest.raises(ValueError, match="text is empty"):
          count_words("")
  ```

+ Put only one call inside each `with`. If there are two, the second one never runs.
