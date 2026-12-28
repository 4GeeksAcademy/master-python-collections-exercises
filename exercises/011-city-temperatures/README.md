# `011` City Temperatures

A weather station gives you a list of tuples. Each one has a city, its minimum temperature and its maximum temperature:

```py
records = [("Madrid", 12, 25), ("Lima", 17, 21), ("Quito", 8, 19)]
```

You can unpack each tuple directly in the `for`, so each value has a name:

```py
for city, low, high in records:
    print(city, high)
```

That is easier to read than `record[0]` and `record[2]`.

## 📝 Instructions:

1. `warm_cities(records, limit)` returns a list with the names of the cities whose **maximum** is equal to or greater than `limit`.

2. `biggest_change(records)` returns the name of the city with the biggest difference between its maximum and its minimum. The list always has at least one city, and there are no ties.

## 📎 Example:

```py
warm_cities(records, 21)  # ['Madrid', 'Lima']
biggest_change(records)  # 'Madrid'
```

## 💡 Hint:

+ For the second function, keep two variables: the biggest change so far, and its city.
