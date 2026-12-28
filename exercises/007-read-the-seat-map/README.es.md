# `007` Leer el mapa de asientos

Un teatro pequeño guarda sus asientos en una lista de listas. Cada lista interior es una fila, `"L"` es un asiento libre y `"X"` es uno ocupado:

```py
room = [
    ["L", "X", "L"],
    ["X", "X", "L"],
]
```

`room[1][2]` es el asiento de la fila 1, columna 2. Primero eliges la fila y después la columna. Las dos empiezan en 0.

## 📝 Instrucciones:

1. `is_free(room, row, column)` retorna `True` si ese asiento está libre y `False` si está ocupado.

2. `count_taken(room)` retorna cuántos asientos están ocupados en toda la sala.

## 📎 Ejemplo:

```py
is_free(room, 1, 2)  # True
is_free(room, 0, 1)  # False
count_taken(room)  # 3
```

## 💡 Pista:

+ Para contar, usa un bucle para las filas y otro dentro para los asientos de cada fila.
