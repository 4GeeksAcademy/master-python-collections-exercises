# `025` Ventas por categoría

Una tienda guarda sus pedidos en una lista. Cada pedido es un diccionario, y dentro hay otra lista con sus artículos:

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

La dueña quiere saber cuánto dinero ha generado cada categoría.

## 📝 Instrucciones:

1. Completa `sales_by_category(orders)`. Retorna un diccionario con cada categoría y el total de sus ventas.

2. El total de un artículo es su precio multiplicado por su cantidad.

3. No cambies los pedidos que recibes.

## 📎 Ejemplo:

```py
print(sales_by_category(orders))  # {'office': 22, 'food': 6}
```

`office` es 4 × 3 del primer pedido más 2 × 5 del segundo.

## 💡 Pistas:

+ Necesitas un bucle dentro de otro: primero los pedidos y después los artículos de cada pedido.

+ La primera vez que ves una categoría, todavía no está en el diccionario. `totals.get(category, 0)` te da `0` en ese caso.
