# `009` From Red to Green

A game needs to check the usernames of its players. This time, the tests came first: somebody wrote down in `test_username.py` how the function should work, and there is no other description.

Now they are all red. Your job is to turn them green, **one at a time**.

## 📝 Instructions:

1. Read `test_username.py`. Each name tells you one rule.

2. Run the tests in the terminal, and stop at the first one that fails:

   ```bash
   pytest -x exercises/009-from-red-to-green/test_username.py
   ```

3. In `app.py`, write the minimum code that makes that test pass. Run them again, and repeat with the next one.

4. When they are all green, improve your code without changing what it does. If you break something, you'll know in one second.

5. Don't change `test_username.py`. Click **Test**: it also checks the same rules with other names.

## 📎 Expected result:

```text
10 passed
```

## 💡 Hints:

+ The order of the rules matters. `test_first_problem_wins` tells you why.

+ `isinstance(name, str)` tells you if a value is a text, and `text[0].isdigit()` if it starts with a number.
