def common_elements(list_a, list_b):
    return set(list_a) & set(list_b)


def only_in_first(list_a, list_b):
    return set(list_a) - set(list_b)


def all_elements(list_a, list_b):
    return set(list_a) | set(list_b)


print(common_elements([5, 1, 3, 3, 8], [3, 8, 9, 5]))
print(only_in_first([5, 1, 3, 3, 8], [3, 8, 9, 5]))
print(all_elements([5, 1, 3, 3, 8], [3, 8, 9, 5]))
