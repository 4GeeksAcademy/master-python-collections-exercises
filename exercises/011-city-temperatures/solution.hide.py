records = [("Madrid", 12, 25), ("Lima", 17, 21), ("Quito", 8, 19)]


def warm_cities(records, limit):
    cities = []
    for city, low, high in records:
        if high >= limit:
            cities.append(city)
    return cities


def biggest_change(records):
    biggest = -1
    biggest_city = ""
    for city, low, high in records:
        if high - low > biggest:
            biggest = high - low
            biggest_city = city
    return biggest_city


print(warm_cities(records, 21))
print(biggest_change(records))
