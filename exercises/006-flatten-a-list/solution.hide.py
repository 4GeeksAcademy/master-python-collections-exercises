def flatten(nested):
    values = []
    for row in nested:
        for value in row:
            values.append(value)
    return values


# Try your function with different values
print(flatten([[1, 2], [3], [], [4, 5, 6]]))
