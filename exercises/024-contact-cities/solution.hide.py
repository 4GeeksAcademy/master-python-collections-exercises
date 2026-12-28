contacts = {
    "Ana": {"phone": "555-0101", "address": {"street": "Sol 4", "city": "Madrid"}},
    "Luis": {"phone": "555-0102"},
}


def city_of(contacts, name):
    contact = contacts.get(name, {})
    address = contact.get("address", {})
    return address.get("city", "Unknown")


def contacts_in(contacts, city):
    return [name for name in contacts if city_of(contacts, name) == city]


print(city_of(contacts, "Ana"))
print(city_of(contacts, "Luis"))
print(contacts_in(contacts, "Madrid"))
