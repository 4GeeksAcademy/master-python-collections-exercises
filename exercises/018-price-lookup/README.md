# `018` Price Lookup

`prices["melon"]` stops the program with a `KeyError` if `"melon"` isn't in the dictionary. `prices.get("melon", 0)` doesn't: it gives you the value of the key or, if it isn't there, the second value you wrote.

## 📝 Instructions:

1. `get_price(prices, product)` returns the price of the product. If it isn't in the dictionary, it returns `0`.

2. `basket_total(prices, basket)` receives a list of products and returns the sum of their prices. The products without a price add `0`.

## 📎 Example:

```py
prices = {"apple": 2, "bread": 3}
get_price(prices, "bread")  # 3
get_price(prices, "melon")  # 0
basket_total(prices, ["apple", "apple", "melon", "bread"])  # 7
```

## 💡 Hint:

+ The second function can call the first one.
