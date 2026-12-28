# `013` Eliminar palabras duplicadas

Un set es muy rápido para responder una pregunta: **¿está este valor dentro?** Se escribe con `in`:

```py
seen = {"hello", "world"}
print("hello" in seen)  # True
seen.add("again")
```

`set()` crea un set vacío. `{}` no: crea un diccionario vacío.

## 📝 Instrucciones:

1. Completa la función `remove_duplicate_words(text)`. Recibe un texto con palabras separadas por espacios.

2. **Retorna** un texto con cada palabra una sola vez, en el orden en que aparece por primera vez.

## 📎 Ejemplo:

```py
print(remove_duplicate_words("hello world and practice makes perfect and hello world again"))
# hello world and practice makes perfect again
```

## 💡 Pistas:

+ `"hello world".split()` te da la lista `['hello', 'world']`, y `" ".join(words)` convierte de nuevo una lista de palabras en un texto.

+ `set(words)` elimina los duplicados, pero pierde el orden. Usa un set para las palabras que ya has visto y una lista para el resultado.
