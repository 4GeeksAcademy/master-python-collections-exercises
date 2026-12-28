# `007` Read the Seat Map

A small theater keeps its seats in a list of lists. Each inner list is a row, `"L"` is a free seat and `"X"` is a taken one:

```py
room = [
    ["L", "X", "L"],
    ["X", "X", "L"],
]
```

`room[1][2]` is the seat in row 1, column 2. First you choose the row, and then the column. Both start at 0.

## 📝 Instructions:

1. `is_free(room, row, column)` returns `True` if that seat is free, and `False` if it is taken.

2. `count_taken(room)` returns how many seats are taken in the whole room.

## 📎 Example:

```py
is_free(room, 1, 2)  # True
is_free(room, 0, 1)  # False
count_taken(room)  # 3
```

## 💡 Hint:

+ To count, use a loop for the rows and another one inside it for the seats of each row.
