def create_grid(rows, columns):
    grid = []
    for number in range(rows):
        grid.append([0] * columns)
    return grid


grid = create_grid(2, 3)
grid[0][0] = 1

for row in grid:
    print(row)
