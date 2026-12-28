# `004` Cambios en la playlist

Estos métodos cambian la propia lista. No crean otra:

| Método | Qué hace |
| ------ | -------- |
| `songs.insert(0, "Intro")` | añade un elemento en una posición |
| `songs.remove("Ads")` | elimina el primer elemento con ese valor. Se detiene con un error si no está |
| `songs.pop()` | elimina el último elemento **y lo retorna** |

## 📝 Instrucciones:

Completa las tres funciones. En este ejercicio **deben cambiar** la lista que reciben.

1. `add_first(songs, song)` añade la canción al principio. No retorna nada.

2. `remove_song(songs, song)` elimina la canción. Si no está en la lista, no cambia nada. No retorna nada.

3. `take_last(songs)` elimina la última canción y la retorna.

## 📎 Ejemplo:

```py
songs = ["Blue", "Ads", "River"]
add_first(songs, "Intro")
remove_song(songs, "Ads")
print(take_last(songs))  # River
print(songs)  # ['Intro', 'Blue']
```

## 💡 Pista:

+ `if song in songs:` te dice si la canción está en la lista.
