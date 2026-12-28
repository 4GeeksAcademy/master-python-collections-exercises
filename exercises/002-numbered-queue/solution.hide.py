def numbered_queue(names):
    queue = []
    for number, name in enumerate(names, start=1):
        queue.append(f"{number}. {name}")
    return queue


print(numbered_queue(["Ana", "Luis"]))
