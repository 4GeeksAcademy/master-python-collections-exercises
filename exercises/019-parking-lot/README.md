# `019` Parking Lot

A parking lot is represented with a list of lists. Each number says what there is in that place:

| Number | Meaning |
| ------ | ------- |
| `0` | road, you can't park here |
| `1` | occupied slot |
| `2` | free slot |

## 📝 Instructions:

1. Complete `parking_summary(parking)`. It returns a dictionary with three keys: `"total"`, `"occupied"` and `"free"`.

2. The road doesn't count in the total.

## 📎 Example:

```py
parking = [
    [1, 0, 2],
    [1, 0, 1],
    [2, 0, 1],
]
print(parking_summary(parking))  # {'total': 6, 'occupied': 4, 'free': 2}
```

## 💡 Hint:

+ Start with the three keys at `0` and go through the grid with two loops.
