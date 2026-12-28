# `002` Una fila numerada

Una panadería muestra su fila en una pantalla, con un número delante de cada nombre.

`enumerate` te da la posición **y** el elemento en cada vuelta del bucle, así que no necesitas un contador:

```py
for position, color in enumerate(["red", "blue"]):
    print(position, color)
# 0 red
# 1 blue
```

Con `enumerate(colors, start=1)` empieza a contar en 1.

## 📝 Instrucciones:

1. Completa `numbered_queue(names)`. Retorna una lista de textos con el número, un punto, un espacio y el nombre.

2. La primera persona tiene el número 1.

## 📎 Ejemplo:

```py
print(numbered_queue(["Ana", "Luis"]))  # ['1. Ana', '2. Luis']
```

## 💡 Pista:

+ Crea una lista vacía y usa `append` para añadir cada texto.
