# `009` The Copied Rows

This program creates a grid of zeros and writes a `1` in the first row. But the `1` appears in **all** the rows.

`[[0] * 3] * 2` creates one row and repeats it. The grid doesn't have two rows: it has **the same row twice**. It is the same problem as in the shared cart.

## 📝 Instructions:

1. Click **Run** and look at the grid.

2. Fix `create_grid(rows, columns)` so each row is a different list.

## 📎 Expected result:

```text
[1, 0, 0]
[0, 0, 0]
```

## 💡 Hints:

+ Create a new row **inside** the loop, and add it to the grid with `append`.

+ `[0] * columns` is fine for one row, because numbers can't be changed from inside.
