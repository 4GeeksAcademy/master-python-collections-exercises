# `012` Common Elements

A **set** is a collection without repeated values. Two sets can be compared:

```py
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)  # {2, 3} intersection: in both
print(a | b)  # {1, 2, 3, 4} union: in any of them
print(a - b)  # {1} difference: in a but not in b
```

## 📝 Instructions:

Complete the three functions. Each one receives two **lists** and returns a **set**.

1. `common_elements(list_a, list_b)`: the elements that appear in both lists.

2. `only_in_first(list_a, list_b)`: the elements that are in `list_a` but not in `list_b`.

3. `all_elements(list_a, list_b)`: the elements that appear in at least one of the lists.

## 📎 Example:

```py
common_elements([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {3, 5, 8}
only_in_first([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {1}
all_elements([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {1, 3, 5, 8, 9}
```

## 💡 Hints:

+ `set(list_a)` turns a list into a set.

+ A set has no order, so its values can be printed in a different order. That is fine.
