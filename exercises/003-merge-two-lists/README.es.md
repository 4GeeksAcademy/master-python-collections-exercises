# `003` Unir dos listas

Dos grupos de amigos van al mismo viaje y necesitas una sola lista de viajeros.

## 📝 Instrucciones:

1. Completa `merge_lists(first, second)`. Retorna una lista **nueva** con todos los nombres de `first`, seguidos de todos los de `second`.

2. No cambies las listas que recibes y mantén los nombres repetidos.

## 📎 Ejemplo:

```py
print(merge_lists(["Ana", "Luis"], ["Eva", "Ana"]))  # ['Ana', 'Luis', 'Eva', 'Ana']
```

## 💡 Pistas:

+ Empieza con una lista vacía, recorre cada lista con un bucle y usa `append`.

+ Cuando funcione, pruébalo en una línea: `+` también une dos listas.
