# `018` Consulta de precios

`prices["melon"]` detiene el programa con un `KeyError` si `"melon"` no está en el diccionario. `prices.get("melon", 0)` no: te da el valor de la clave o, si no está, el segundo valor que escribiste.

## 📝 Instrucciones:

1. `get_price(prices, product)` retorna el precio del producto. Si no está en el diccionario, retorna `0`.

2. `basket_total(prices, basket)` recibe una lista de productos y retorna la suma de sus precios. Los productos sin precio suman `0`.

## 📎 Ejemplo:

```py
prices = {"apple": 2, "bread": 3}
get_price(prices, "bread")  # 3
get_price(prices, "melon")  # 0
basket_total(prices, ["apple", "apple", "melon", "bread"])  # 7
```

## 💡 Pista:

+ La segunda función puede llamar a la primera.
