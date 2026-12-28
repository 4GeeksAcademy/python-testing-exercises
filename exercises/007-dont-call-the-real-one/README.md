# `007` Don't Call the Real One

`what_to_take(city)` asks a weather service for the temperature, and gives you advice:

| Temperature | Advice |
| ----------- | ------ |
| Below 10 | `Take a coat` |
| 10 to 29 | `Enjoy the day` |
| 30 or more | `Take water` |
| The service raises `ConnectionError` | `No data` |

The real service is slow, it charges for each call, and it gives a different temperature every day. You can't test with it.

## 📝 Instructions:

1. Click **Run** a few times. The answer changes.

2. In `test_weather.py`, replace `get_temperature` with `patch`, and test the four rows of the table, with their limits.

3. Check that the service receives the city that you asked for, and that it's called **only once**.

4. None of your tests can call the real service.

5. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/007-dont-call-the-real-one/test_weather.py
```

```text
6 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ `patch` changes a function for a fake one, only inside the `with`:

  ```python
  def test_greeting():
      with patch("app.get_name", return_value="Ana") as fake:
          assert greeting(7) == "Hello, Ana"
      fake.assert_called_once_with(7)
  ```

+ The name in `patch` is `app.` and the function, because `app.py` is the file that uses it.

+ With `side_effect=ConnectionError`, the fake raises that error instead of returning something.
