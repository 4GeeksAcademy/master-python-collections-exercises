# `020` Square Odd Numbers

A **list comprehension** builds a new list in a single line, and it can filter values with an `if`:

```py
numbers = [1, 2, 3, 4]
doubled_evens = [n * 2 for n in numbers if n % 2 == 0]  # [4, 8]
```

You can read it like this: "`n * 2`, for each `n` in `numbers`, if `n` is even".

## 📝 Instructions:

1. Complete `square_odd_numbers(numbers)`. It receives a list of whole numbers.

2. **Return** a list with the square of each **odd** number, in the same order. Use a list comprehension.

## 📎 Example:

```py
print(square_odd_numbers([1, 2, 3, 4, 5]))  # [1, 9, 25]
```

## 💡 Hint:

+ `n ** 2` is the square of `n`.
