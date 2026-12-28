def merge_lists(first, second):
    merged = []
    for name in first:
        merged.append(name)
    for name in second:
        merged.append(name)
    return merged


print(merge_lists(["Ana", "Luis"], ["Eva", "Ana"]))
