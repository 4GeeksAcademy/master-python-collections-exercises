# `008` The Shared Cart

The store adds a free gift to some orders. To compare prices, it needs both lists: the original cart and the cart with the gift.

But something is wrong: the gift also appears in the original cart.

When you write `b = a` with a list, Python **doesn't create another list**. Now the same list has two names, so a change made with one name is also visible with the other. This is called **aliasing**.

## 📝 Instructions:

1. Click **Run** and compare the two lists. They should be different.

2. Fix `add_gift` so it returns a **new** list with the gift at the end, and leaves the list it receives as it was.

## 📎 Example:

```py
cart = ["book", "pen"]
print(add_gift(cart))  # ['book', 'pen', 'gift']
print(cart)  # ['book', 'pen']
```

## 💡 Hint:

+ `a.copy()` and `a[:]` create a new list with the same items.
