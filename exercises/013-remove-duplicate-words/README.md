# `013` Remove Duplicate Words

A set is very fast to answer one question: **is this value inside?** You write it with `in`:

```py
seen = {"hello", "world"}
print("hello" in seen)  # True
seen.add("again")
```

`set()` creates an empty set. `{}` doesn't: it creates an empty dictionary.

## 📝 Instructions:

1. Complete the function `remove_duplicate_words(text)`. It receives a text with words separated by spaces.

2. **Return** a text with each word only once, in the order in which it appears for the first time.

## 📎 Example:

```py
print(remove_duplicate_words("hello world and practice makes perfect and hello world again"))
# hello world and practice makes perfect again
```

## 💡 Hints:

+ `"hello world".split()` gives you the list `['hello', 'world']`, and `" ".join(words)` turns a list of words into a text again.

+ `set(words)` removes the duplicates, but it loses the order. Use a set for the words you have already seen, and a list for the result.
