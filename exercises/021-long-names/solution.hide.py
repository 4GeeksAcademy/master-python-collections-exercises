def long_names(names, length):
    return [name.upper() for name in names if len(name) > length]


print(long_names(["Ana", "Marcela", "Tom", "Ignacio"], 3))
