from typing import TypedDict


class Person(TypedDict):
    name: str
    age: int


new_person: Person = {
      "name": "nitish",
      "age": "35"  # ty: ignore[invalid-argument-type]
}

<<<<<<< HEAD
print(new_person)
=======
print(new_person)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
