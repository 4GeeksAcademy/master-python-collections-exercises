# `024` Ciudades de los contactos

En esta agenda, cada valor del diccionario es otro diccionario, y la dirección es uno más:

```py
contacts = {
    "Ana": {"phone": "555-0101", "address": {"street": "Sol 4", "city": "Madrid"}},
    "Luis": {"phone": "555-0102"},
}
```

`contacts["Ana"]["address"]["city"]` es `"Madrid"`. Pero Luis no tiene dirección: con él, la misma línea detiene el programa con un `KeyError`.

## 📝 Instrucciones:

1. `city_of(contacts, name)` retorna la ciudad de un contacto. Retorna `"Unknown"` si el contacto no existe, no tiene dirección o la dirección no tiene ciudad.

2. `contacts_in(contacts, city)` retorna una lista con los nombres de los contactos que viven en esa ciudad.

## 📎 Ejemplo:

```py
city_of(contacts, "Ana")  # 'Madrid'
city_of(contacts, "Luis")  # 'Unknown'
city_of(contacts, "Eva")  # 'Unknown'
contacts_in(contacts, "Madrid")  # ['Ana']
```

## 💡 Pistas:

+ Ve paso a paso: primero el contacto, después la dirección y después la ciudad.

+ `contacts.get(name, {})` te da un diccionario vacío si el contacto no existe, y puedes seguir pidiéndole claves con `.get`.

+ `for name in contacts` recorre las claves.
