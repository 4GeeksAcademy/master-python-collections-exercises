# `003` Merge Two Lists

Two groups of friends are going to the same trip, and you need only one list of travelers.

## 📝 Instructions:

1. Complete `merge_lists(first, second)`. It returns a **new** list with all the names of `first`, followed by all the names of `second`.

2. Don't change the lists you receive, and keep the repeated names.

## 📎 Example:

```py
print(merge_lists(["Ana", "Luis"], ["Eva", "Ana"]))  # ['Ana', 'Luis', 'Eva', 'Ana']
```

## 💡 Hints:

+ Start with an empty list, go through each list with a loop and use `append`.

+ When it works, try it in one line: `+` also joins two lists.
