from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int
    email: str

new_person: Person = {
    'name': "Avineesh",
    'age': 23,
    'email': "acb@example.com"

}

print(new_person)