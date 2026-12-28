def add_first(songs, song):
    songs.insert(0, song)


def remove_song(songs, song):
    if song in songs:
        songs.remove(song)


def take_last(songs):
    return songs.pop()


songs = ["Blue", "Ads", "River"]
add_first(songs, "Intro")
remove_song(songs, "Ads")
print(take_last(songs))
print(songs)
