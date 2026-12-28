# `015` Letter Counter

Counting is one of the most common uses of a dictionary: the key is what you count, and the value is how many times it appears.

## 📝 Instructions:

1. Complete `count_letters(text)`. It returns a dictionary with each letter and the number of times it appears.

2. Uppercase and lowercase are the same letter: count all of them as lowercase.

3. Don't count the spaces.

## 📎 Example:

```py
print(count_letters("Hello World"))
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
```

## 💡 Hints:

+ `"Hello".lower()` gives you `"hello"`.

+ You can go through a text with a `for`, letter by letter.

+ The first time you see a letter, it isn't in the dictionary yet: start it at `1`. The next times, add `1`.
