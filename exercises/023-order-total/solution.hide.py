items = [
    {"name": "Notebook", "price": 4, "quantity": 3},
    {"name": "Pen", "price": 2, "quantity": 5},
]


def item_names(items):
    return [item["name"] for item in items]


def order_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


print(item_names(items))
print(order_total(items))
