def create_grid(rows, columns):
    return [[0] * columns] * rows


grid = create_grid(2, 3)
grid[0][0] = 1

for row in grid:
    print(row)
