# `023` Total del pedido

Los datos reales suelen llegar como una **lista de diccionarios**. Cada diccionario es una cosa y todos tienen las mismas claves:

```py
items = [
    {"name": "Notebook", "price": 4, "quantity": 3},
    {"name": "Pen", "price": 2, "quantity": 5},
]
```

`items[0]` es el primer diccionario, e `items[0]["price"]` es su precio.

## 📝 Instrucciones:

1. `item_names(items)` retorna una lista con los nombres.

2. `order_total(items)` retorna cuánto cuesta el pedido: la suma del precio de cada artículo multiplicado por su cantidad.

## 📎 Ejemplo:

```py
item_names(items)  # ['Notebook', 'Pen']
order_total(items)  # 22
```

## 💡 Pista:

+ En `for item in items`, cada `item` es un diccionario, así que puedes escribir `item["name"]`.
