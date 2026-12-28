# `020` Cuadrado de los impares

Un **list comprehension** construye una lista nueva en una sola línea, y puede filtrar valores con un `if`:

```py
numbers = [1, 2, 3, 4]
doubled_evens = [n * 2 for n in numbers if n % 2 == 0]  # [4, 8]
```

Puedes leerlo así: "`n * 2`, por cada `n` en `numbers`, si `n` es par".

## 📝 Instrucciones:

1. Completa `square_odd_numbers(numbers)`. Recibe una lista de números enteros.

2. **Retorna** una lista con el cuadrado de cada número **impar**, en el mismo orden. Usa un list comprehension.

## 📎 Ejemplo:

```py
print(square_odd_numbers([1, 2, 3, 4, 5]))  # [1, 9, 25]
```

## 💡 Pista:

+ `n ** 2` es el cuadrado de `n`.
