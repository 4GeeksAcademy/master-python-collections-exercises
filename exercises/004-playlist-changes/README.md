# `004` Playlist Changes

These methods change the list itself. They don't create another one:

| Method | What it does |
| ------ | ------------ |
| `songs.insert(0, "Intro")` | adds an item in a position |
| `songs.remove("Ads")` | removes the first item with that value. It stops with an error if it isn't there |
| `songs.pop()` | removes the last item **and returns it** |

## 📝 Instructions:

Complete the three functions. In this exercise they **must change** the list they receive.

1. `add_first(songs, song)` adds the song at the beginning. It returns nothing.

2. `remove_song(songs, song)` removes the song. If it isn't in the list, it changes nothing. It returns nothing.

3. `take_last(songs)` removes the last song and returns it.

## 📎 Example:

```py
songs = ["Blue", "Ads", "River"]
add_first(songs, "Intro")
remove_song(songs, "Ads")
print(take_last(songs))  # River
print(songs)  # ['Intro', 'Blue']
```

## 💡 Hint:

+ `if song in songs:` tells you if the song is in the list.
