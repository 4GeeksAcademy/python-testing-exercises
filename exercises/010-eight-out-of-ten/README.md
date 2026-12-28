# `010` Eight out of Ten

A parking lot trusts you with the most important function of its business. These are its rules:

- The first 30 minutes are free, with minute 30 included.
- After that, each hour costs 2, and it's paid from the first minute. An hour that has started is paid complete.
- Nobody pays more than 15.
- A lost ticket always costs 20, even after five minutes.
- A negative number of minutes raises `ValueError`.

| Call | Result |
| ---- | ------ |
| `parking_fee(25)` | `0` |
| `parking_fee(45)` | `2` |
| `parking_fee(90)` | `4` |
| `parking_fee(1000)` | `15` |
| `parking_fee(90, lost_ticket=True)` | `20` |

We broke the function in **ten** different ways. How many will your tests catch?

## 📝 Instructions:

1. Before you write any test, make a list of the values that you would check for each rule.

2. Write your tests in `test_parking.py`. You need to catch at least **eight** of the ten bugs.

3. If you miss some, read the clues in the result of the tests. Can you get all ten?

4. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/010-eight-out-of-ten/test_parking.py
```

```text
12 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ The table shows you normal cases. The bugs are on the edges: what happens at 30, 31, 60 and 61 minutes?

+ The two examples of a long stay and a lost ticket are not enough. Which is the shortest stay that reaches 15?
