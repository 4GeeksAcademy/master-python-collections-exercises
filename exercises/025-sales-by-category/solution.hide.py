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


def sales_by_category(orders):
    totals = {}
    for order in orders:
        for item in order["items"]:
            category = item["category"]
            totals[category] = totals.get(category, 0) + item["price"] * item["quantity"]
    return totals


print(sales_by_category(orders))
