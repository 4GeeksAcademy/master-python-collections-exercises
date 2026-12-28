def get_price(prices, product):
    return prices.get(product, 0)


def basket_total(prices, basket):
    total = 0
    for product in basket:
        total += get_price(prices, product)
    return total


prices = {"apple": 2, "bread": 3}
print(get_price(prices, "bread"))
print(get_price(prices, "melon"))
print(basket_total(prices, ["apple", "apple", "melon", "bread"]))
