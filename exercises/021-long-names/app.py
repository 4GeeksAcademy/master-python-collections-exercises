def long_names(names, length):
    result = []
    for name in names:
        if len(name) > length:
            result.append(name.upper())
    return result


print(long_names(["Ana", "Marcela", "Tom", "Ignacio"], 3))
