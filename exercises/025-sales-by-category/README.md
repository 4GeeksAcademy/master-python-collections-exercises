# `025` Sales by Category

A store keeps its orders in a list. Each order is a dictionary, and inside it there is another list with its items:

```py
orders = [
    {
        "id": 1,
        "customer": "Ana",
        "items": [
            {"name": "Notebook", "category": "office", "price": 4, "quantity": 3},
            {"name": "Apple", "category": "food", "price": 1, "quantity": 6},
        ],
    },
    {
        "id": 2,
        "customer": "Luis",
        "items": [{"name": "Pen", "category": "office", "price": 2, "quantity": 5}],
    },
]
```

The owner wants to know how much money each category made.

## 📝 Instructions:

1. Complete `sales_by_category(orders)`. It returns a dictionary with each category and the total of its sales.

2. The total of an item is its price multiplied by its quantity.

3. Don't change the orders you receive.

## 📎 Example:

```py
print(sales_by_category(orders))  # {'office': 22, 'food': 6}
```

`office` is 4 × 3 from the first order plus 2 × 5 from the second one.

## 💡 Hints:

+ You need a loop inside another loop: first the orders, and then the items of each order.

+ The first time you see a category, it isn't in the dictionary yet. `totals.get(category, 0)` gives you `0` in that case.
