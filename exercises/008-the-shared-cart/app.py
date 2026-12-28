def add_gift(cart):
    cart_with_gift = cart
    cart_with_gift.append("gift")
    return cart_with_gift


cart = ["book", "pen"]
cart_with_gift = add_gift(cart)

print(cart)  # It should be ['book', 'pen']
print(cart_with_gift)  # ['book', 'pen', 'gift']
