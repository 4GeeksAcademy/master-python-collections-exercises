# `002` Numbered Queue

A bakery shows its queue on a screen, with a number before each name.

`enumerate` gives you the position **and** the item in each turn of the loop, so you don't need a counter:

```py
for position, color in enumerate(["red", "blue"]):
    print(position, color)
# 0 red
# 1 blue
```

With `enumerate(colors, start=1)`, it starts counting at 1.

## 📝 Instructions:

1. Complete `numbered_queue(names)`. It returns a list of texts with the number, a dot, a space and the name.

2. The first person has the number 1.

## 📎 Example:

```py
print(numbered_queue(["Ana", "Luis"]))  # ['1. Ana', '2. Luis']
```

## 💡 Hint:

+ Create an empty list and use `append` to add each text.
