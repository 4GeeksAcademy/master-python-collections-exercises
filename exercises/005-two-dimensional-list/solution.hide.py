def two_dimensional_list(rows, columns):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(columns):
            row.append(i * j)
        matrix.append(row)
    return matrix


# Try your function with different values
print(two_dimensional_list(3, 5))
