# `001` Los últimos elementos

La posición `0` es el primer elemento de una lista. Las **posiciones negativas** cuentan desde el final: `-1` es el último elemento y `-2` es el anterior.

Un **slice** toma una parte de una lista: `items[start:end]` va desde `start` hasta la posición anterior a `end`. Si dejas uno vacío, va desde el principio o hasta el final.

```py
days = ["Mon", "Tue", "Wed", "Thu"]
days[-2]  # 'Wed'
days[1:3]  # ['Tue', 'Wed']
days[2:]  # ['Wed', 'Thu']
```

## 📝 Instrucciones:

Completa las tres funciones. Todas reciben una lista llamada `items`.

1. `last_item(items)` retorna el último elemento.

2. `last_three(items)` retorna una lista con los tres últimos elementos.

3. `without_ends(items)` retorna una lista sin el primer elemento ni el último.

## 📎 Ejemplo:

```py
last_item(["a", "b", "c", "d"])  # 'd'
last_three(["a", "b", "c", "d"])  # ['b', 'c', 'd']
without_ends(["a", "b", "c", "d"])  # ['b', 'c']
```

## 💡 Pista:

+ También puedes usar posiciones negativas en un slice.
