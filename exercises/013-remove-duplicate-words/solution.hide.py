def remove_duplicate_words(text):
    seen = set()
    result = []
    for word in text.split():
        if word not in seen:
            seen.add(word)
            result.append(word)
    return " ".join(result)


# Try your function with different values
print(remove_duplicate_words("hello world and practice makes perfect and hello world again"))
