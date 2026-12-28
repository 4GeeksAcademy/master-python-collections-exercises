# `010` Split the Bill

A function can return two values at once. Python puts them in a **tuple**, which is like a list that can't change:

```py
def first_and_last(items):
    return items[0], items[-1]


first, last = first_and_last(["a", "b", "c"])
```

The last line **unpacks** the tuple: `first` is `'a'` and `last` is `'c'`.

## 📝 Instructions:

Some friends split the bill in whole coins. The coins that can't be divided are left for the tip.

1. Complete `split_bill(coins, people)`. It returns two values: how much each person pays and how many coins are left.

2. At the end of the program, unpack the result into two variables, `each` and `left`, and print them with the text of the example.

## 📎 Expected result:

With 50 coins and 3 people:

```text
Each pays 16, and 2 are left
```

## 💡 Hint:

+ `//` divides without decimals, and `%` gives you the remainder.
