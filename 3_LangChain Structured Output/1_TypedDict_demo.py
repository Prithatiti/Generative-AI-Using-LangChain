from typing import TypedDict


class Person(TypedDict):
    name: str
    age: int


new_person: Person = {
      "name": "nitish",
      "age": "35"  # ty: ignore[invalid-argument-type]
}

print(new_person)
