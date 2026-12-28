# `022` Precios con descuento

Los diccionarios también tienen comprehensions. La clave y el valor se separan con dos puntos:

```py
ages = {"Ana": 20, "Luis": 30}
next_year = {name: age + 1 for name, age in ages.items()}  # {'Ana': 21, 'Luis': 31}
```

## 📝 Instrucciones:

1. Completa `apply_discount(prices, percent)`. Retorna un diccionario **nuevo** con los mismos productos y sus precios después del descuento. Usa un dictionary comprehension.

2. No cambies los precios originales.

## 📎 Ejemplo:

```py
print(apply_discount({"lamp": 40, "rug": 80}, 25))  # {'lamp': 30.0, 'rug': 60.0}
```

## 💡 Pista:

+ Con un descuento del 25 por ciento pagas el 75 por ciento: `price * (100 - percent) / 100`.
