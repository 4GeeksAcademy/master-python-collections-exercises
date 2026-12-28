# `012` Elementos en común

Un **set** (conjunto) es una colección sin valores repetidos. Dos sets se pueden comparar:

```py
a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)  # {2, 3} intersection: in both
print(a | b)  # {1, 2, 3, 4} union: in any of them
print(a - b)  # {1} difference: in a but not in b
```

## 📝 Instrucciones:

Completa las tres funciones. Cada una recibe dos **listas** y retorna un **set**.

1. `common_elements(list_a, list_b)`: los elementos que aparecen en las dos listas.

2. `only_in_first(list_a, list_b)`: los elementos que están en `list_a` pero no en `list_b`.

3. `all_elements(list_a, list_b)`: los elementos que aparecen en al menos una de las listas.

## 📎 Ejemplo:

```py
common_elements([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {3, 5, 8}
only_in_first([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {1}
all_elements([5, 1, 3, 3, 8], [3, 8, 9, 5])  # {1, 3, 5, 8, 9}
```

## 💡 Pistas:

+ `set(list_a)` convierte una lista en un set.

+ Un set no tiene orden, así que sus valores pueden imprimirse en otro orden. Es correcto.
