# `001` Last Items

Position `0` is the first item of a list. **Negative positions** count from the end: `-1` is the last item and `-2` is the one before it.

A **slice** takes a part of a list: `items[start:end]` goes from `start` to the position before `end`. If you leave one of them empty, it goes from the beginning or to the end.

```py
days = ["Mon", "Tue", "Wed", "Thu"]
days[-2]  # 'Wed'
days[1:3]  # ['Tue', 'Wed']
days[2:]  # ['Wed', 'Thu']
```

## 📝 Instructions:

Complete the three functions. All of them receive a list called `items`.

1. `last_item(items)` returns the last item.

2. `last_three(items)` returns a list with the last three items.

3. `without_ends(items)` returns a list without the first and the last item.

## 📎 Example:

```py
last_item(["a", "b", "c", "d"])  # 'd'
last_three(["a", "b", "c", "d"])  # ['b', 'c', 'd']
without_ends(["a", "b", "c", "d"])  # ['b', 'c']
```

## 💡 Hint:

+ You can use negative positions in a slice too.
