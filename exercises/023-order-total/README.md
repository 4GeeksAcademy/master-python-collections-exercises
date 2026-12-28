# `023` Order Total

Real data often comes as a **list of dictionaries**. Each dictionary is one thing, and all of them have the same keys:

```py
items = [
    {"name": "Notebook", "price": 4, "quantity": 3},
    {"name": "Pen", "price": 2, "quantity": 5},
]
```

`items[0]` is the first dictionary, and `items[0]["price"]` is its price.

## 📝 Instructions:

1. `item_names(items)` returns a list with the names.

2. `order_total(items)` returns how much the order costs: the sum of the price of each item multiplied by its quantity.

## 📎 Example:

```py
item_names(items)  # ['Notebook', 'Pen']
order_total(items)  # 22
```

## 💡 Hint:

+ In `for item in items`, each `item` is a dictionary, so you can write `item["name"]`.
