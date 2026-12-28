def square_odd_numbers(numbers):
    return [number ** 2 for number in numbers if number % 2 != 0]


print(square_odd_numbers([1, 2, 3, 4, 5]))
