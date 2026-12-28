<!-- hide -->

# 🐍 Python Testing at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-testing-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-testing-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 10 auto-graded Python exercises

Now you write the tests. Each exercise checks them against broken versions of the code: a good test is one that fails when it has to.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Write a test, and choose the values where bugs hide |
| `003-004` | `parametrize` and errors that must happen |
| `005-006` | Fixtures and files that don't leave a trace |
| `007-008` | Replace a service, and test asynchronous code |
| `009` | Write the code from the tests |
| `010` | A complete suite, against ten bugs |

- **Difficulty:** intermediate
- **Duration:** about 4 hours
- **Before you start:** you need functions, lists, dictionaries, files, `raise`, and `async` and `await`.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-testing-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 pytest-asyncio==1.5.0 mock
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-testing-exercises.git
cd python-testing-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the code that you'll test. It's correct, except in exercise `009`, where you write it.
3. `test_<topic>.py`: **your tests**. You write them here.
4. `test.py`: the automatic grader. It runs your tests with the correct code and with broken versions.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Keep practicing

- [Python Debugging](https://github.com/4GeeksAcademy/python-debugging-exercises/blob/main/README.md): find and fix the bugs that your tests discover.
- [Python Async Programming](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.md): to review `async`, `await` and `gather`.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-testing-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-testing-exercises/issues/new).
