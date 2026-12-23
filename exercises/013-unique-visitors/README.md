# `013` Unique Visitors

A museum writes down each person who comes in. Some of them come more than once.

A set is very fast to answer one question: **is this item inside?** You write it with `in`:

```py
seen = {"Ana", "Luis"}
"Ana" in seen  # True
seen.add("Eva")
```

`set()` creates an empty set. `{}` doesn't: it creates an empty dictionary.

## 📝 Instructions:

1. `count_unique(visitors)` returns how many **different** people came.

2. `first_visits(visitors)` returns a **list** without repeated names, in the order in which each person came for the first time.

## 📎 Example:

```py
visitors = ["Luis", "Ana", "Luis", "Eva", "Ana"]
count_unique(visitors)  # 3
first_visits(visitors)  # ['Luis', 'Ana', 'Eva']
```

## 💡 Hints:

+ A set has no order, so `list(set(visitors))` can give you the names in any order.

+ Use a set for the people you have already seen, and a list for the result.
