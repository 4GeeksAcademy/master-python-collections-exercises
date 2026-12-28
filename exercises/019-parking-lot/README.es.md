# `019` El aparcamiento

Un aparcamiento se representa con una lista de listas. Cada número dice qué hay en ese lugar:

| Número | Significado |
| ------ | ----------- |
| `0` | vía de paso, aquí no se puede aparcar |
| `1` | plaza ocupada |
| `2` | plaza libre |

## 📝 Instrucciones:

1. Completa `parking_summary(parking)`. Retorna un diccionario con tres claves: `"total"`, `"occupied"` y `"free"`.

2. La vía de paso no cuenta en el total.

## 📎 Ejemplo:

```py
parking = [
    [1, 0, 2],
    [1, 0, 1],
    [2, 0, 1],
]
print(parking_summary(parking))  # {'total': 6, 'occupied': 4, 'free': 2}
```

## 💡 Pista:

+ Empieza con las tres claves en `0` y recorre la cuadrícula con dos bucles.
