room = [
    ["L", "X", "L"],
    ["X", "X", "L"],
]


def is_free(room, row, column):
    return room[row][column] == "L"


def count_taken(room):
    taken = 0
    for row in room:
        for seat in row:
            if seat == "X":
                taken += 1
    return taken


print(is_free(room, 1, 2))
print(is_free(room, 0, 1))
print(count_taken(room))
