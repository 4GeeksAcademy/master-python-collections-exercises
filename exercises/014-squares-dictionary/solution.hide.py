def squares_dictionary(n):
    squares = {}
    for number in range(1, n + 1):
        squares[number] = number ** 2
    return squares


# Try your function with different values
print(squares_dictionary(5))
