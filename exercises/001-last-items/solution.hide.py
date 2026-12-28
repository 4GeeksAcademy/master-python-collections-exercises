def last_item(items):
    return items[-1]


def last_three(items):
    return items[-3:]


def without_ends(items):
    return items[1:-1]


letters = ["a", "b", "c", "d"]
print(last_item(letters))
print(last_three(letters))
print(without_ends(letters))
