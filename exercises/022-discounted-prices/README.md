# `022` Discounted Prices

Dictionaries have comprehensions too. The key and the value are separated by a colon:

```py
ages = {"Ana": 20, "Luis": 30}
next_year = {name: age + 1 for name, age in ages.items()}  # {'Ana': 21, 'Luis': 31}
```

## 📝 Instructions:

1. Complete `apply_discount(prices, percent)`. It returns a **new** dictionary with the same products and their prices after the discount. Use a dictionary comprehension.

2. Don't change the original prices.

## 📎 Example:

```py
print(apply_discount({"lamp": 40, "rug": 80}, 25))  # {'lamp': 30.0, 'rug': 60.0}
```

## 💡 Hint:

+ With a discount of 25 percent, you pay 75 percent: `price * (100 - percent) / 100`.
