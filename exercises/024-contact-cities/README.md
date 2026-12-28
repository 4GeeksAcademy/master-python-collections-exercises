# `024` Contact Cities

In this contact book, each value of the dictionary is another dictionary, and the address is one more:

```py
contacts = {
    "Ana": {"phone": "555-0101", "address": {"street": "Sol 4", "city": "Madrid"}},
    "Luis": {"phone": "555-0102"},
}
```

`contacts["Ana"]["address"]["city"]` is `"Madrid"`. But Luis has no address: with him, the same line stops the program with a `KeyError`.

## 📝 Instructions:

1. `city_of(contacts, name)` returns the city of a contact. It returns `"Unknown"` if the contact doesn't exist, has no address, or the address has no city.

2. `contacts_in(contacts, city)` returns a list with the names of the contacts who live in that city.

## 📎 Example:

```py
city_of(contacts, "Ana")  # 'Madrid'
city_of(contacts, "Luis")  # 'Unknown'
city_of(contacts, "Eva")  # 'Unknown'
contacts_in(contacts, "Madrid")  # ['Ana']
```

## 💡 Hints:

+ Go step by step: first the contact, then the address, and then the city.

+ `contacts.get(name, {})` gives you an empty dictionary if the contact doesn't exist, and you can keep asking it for keys with `.get`.

+ `for name in contacts` goes through the keys.
