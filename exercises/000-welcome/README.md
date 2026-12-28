# `000` Welcome to Python Testing

We are very excited to have you here! 🎉

Until now, you clicked **Test** and somebody else's tests checked your code. In this LearnPack it's the other way around: the code is already written, and **you write the tests**.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Write a test, and choose the values where bugs hide |
| `003-004` | `parametrize` and errors that must happen |
| `005-006` | Fixtures and files that don't leave a trace |
| `007-008` | Replace a service, and test asynchronous code |
| `009` | Write the code from the tests |
| `010` | A complete suite, against ten bugs |

## How to work on each exercise

1. Read the instructions and `app.py`. The code is correct, so don't change it.
2. Write your tests in `test_<topic>.py`.
3. Run them in the terminal, for example:

   ```bash
   pytest exercises/001-your-first-test/test_minutes.py
   ```

4. Click **Test** and iterate until everything passes.

## Who tests the tests?

A test that always passes is useless. That's why **Test** does two things:

- It runs your tests with the correct code. They must **pass**.
- It runs them again with broken versions of the code. They must **fail**.

If your tests don't notice a bug, you'll see a clue like this one:

```text
1 of 4 bugs not caught. Look at: the limit itself
```

> Don't open `mutants.hide.py` before you finish: it contains the bugs.

Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the tests for you. You only need what you have already learned: functions, lists, dictionaries, files, `raise` and `async`.

Click **Next →** in the top right corner when you are ready.
