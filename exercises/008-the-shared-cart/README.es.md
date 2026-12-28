# `008` El carrito compartido

La tienda añade un regalo a algunos pedidos. Para comparar precios necesita las dos listas: el carrito original y el carrito con el regalo.

Pero algo va mal: el regalo también aparece en el carrito original.

Cuando escribes `b = a` con una lista, Python **no crea otra lista**. Ahora la misma lista tiene dos nombres, así que un cambio hecho con un nombre también se ve con el otro. Esto se llama **aliasing**.

## 📝 Instrucciones:

1. Haz clic en **Run** y compara las dos listas. Deberían ser distintas.

2. Corrige `add_gift` para que retorne una lista **nueva** con el regalo al final y deje como estaba la lista que recibe.

## 📎 Ejemplo:

```py
cart = ["book", "pen"]
print(add_gift(cart))  # ['book', 'pen', 'gift']
print(cart)  # ['book', 'pen']
```

## 💡 Pista:

+ `a.copy()` y `a[:]` crean una lista nueva con los mismos elementos.
