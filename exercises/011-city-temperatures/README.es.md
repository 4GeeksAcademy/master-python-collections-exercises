# `011` Temperaturas de las ciudades

Una estación meteorológica te da una lista de tuplas. Cada una tiene una ciudad, su temperatura mínima y su temperatura máxima:

```py
records = [("Madrid", 12, 25), ("Lima", 17, 21), ("Quito", 8, 19)]
```

Puedes desempaquetar cada tupla directamente en el `for`, y así cada valor tiene un nombre:

```py
for city, low, high in records:
    print(city, high)
```

Es más fácil de leer que `record[0]` y `record[2]`.

## 📝 Instrucciones:

1. `warm_cities(records, limit)` retorna una lista con los nombres de las ciudades cuya **máxima** es igual o mayor que `limit`.

2. `biggest_change(records)` retorna el nombre de la ciudad con la mayor diferencia entre su máxima y su mínima. La lista siempre tiene al menos una ciudad y no hay empates.

## 📎 Ejemplo:

```py
warm_cities(records, 21)  # ['Madrid', 'Lima']
biggest_change(records)  # 'Madrid'
```

## 💡 Pista:

+ Para la segunda función, guarda dos variables: el mayor cambio hasta ahora y su ciudad.
