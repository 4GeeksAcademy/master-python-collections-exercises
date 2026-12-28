def apply_discount(prices, percent):
    return {product: price * (100 - percent) / 100 for product, price in prices.items()}


print(apply_discount({"lamp": 40, "rug": 80}, 25))
