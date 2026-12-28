# `002` On the Edge

An online store has a simple rule: shipping costs 5, and it's free for orders of **50 or more**.

Most bugs don't hide in the middle, with an order of 20 or 200. They hide on the edge.

## 📝 Instructions:

1. In `test_shipping.py`, write a test for each of these orders: a small one, a big one, one of exactly 50, and one of a single cent less than 50.

2. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/002-on-the-edge/test_shipping.py
```

```text
4 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ When you see `>=`, `>`, `<=` or `<` in a rule, test the limit and the value next to it.

+ Which test would fail if somebody wrote `>` instead of `>=`?
