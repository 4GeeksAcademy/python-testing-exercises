# `012` Two Event Days

An event lasts two days, Friday and Saturday. The door gives you a list of names for each day, and some people passed the door more than once.

A **set** has no repeated items, and it can be compared with another set:

| Operation | Result |
| --------- | ------ |
| `a & b` | items that are in both |
| `a - b` | items that are in `a` but not in `b` |
| `a \| b` | items that are in either of them |

## 📝 Instructions:

Complete the three functions. Each one receives two **lists** and returns a **set**.

1. `both_days(friday, saturday)`: people who came on both days.

2. `only_friday(friday, saturday)`: people who came on Friday but not on Saturday.

3. `everyone(friday, saturday)`: people who came on at least one day.

## 📎 Example:

```py
friday = ["Ana", "Luis", "Ana", "Eva"]
saturday = ["Eva", "Tom"]

both_days(friday, saturday)  # {'Eva'}
only_friday(friday, saturday)  # {'Ana', 'Luis'}
everyone(friday, saturday)  # {'Ana', 'Luis', 'Eva', 'Tom'}
```

## 💡 Hints:

+ `set(["Ana", "Ana"])` turns a list into a set: `{'Ana'}`.

+ A set has no order, so the names can be printed in a different order each time. That is fine.
