# `008` The Slow Shops

`compare_prices(shops, ask_price)` asks several shops for a price at the same time, and returns a dictionary with the answers. If a shop raises `TimeoutError`, its price is `None`, and the others are not lost:

```python
{"North": 12, "South": None, "Center": 9}
```

The function receives `ask_price` as a parameter. That makes it easy to test: in your tests, you pass it a coroutine that answers what you want.

## 📝 Instructions:

1. In `test_prices.py`, write a coroutine that takes the place of the real shops. It must give a different price to each one, and raise `TimeoutError` for one of them.

2. Write at least three asynchronous tests: all the shops answer, one of them doesn't, and there are no shops.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/008-the-slow-shops/test_prices.py
```

```text
3 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ An asynchronous test needs `async def`, `await` and this mark:

  ```python
  @pytest.mark.asyncio
  async def test_get_name():
      assert await get_name(7) == "Ana"
  ```

+ Compare the complete dictionary. If you check only one shop, you won't notice what happens with the others.
