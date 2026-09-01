"""
File: 1_TypedDict_demo.py
Module: 3_LangChain Structured Output
Purpose: Demonstrates TypedDict for type-safe dictionary definitions
Description: This script shows how to use Python's TypedDict for defining
             structured schemas with type hints at runtime.

Key Concepts:
- TypedDict: Runtime type hints for dictionaries
- Type Safety: Ensures dictionary keys and value types
- Structured Output: Define expected output schemas
- Type Validation: Catch type errors during development

Note: Type hints in Python 3.8+ are helpful for documentation and IDE support

"""

# Import TypedDict from typing module
from typing import TypedDict


# Define a TypedDict schema for a Person
class Person(TypedDict):
    name: str
    age: int


# Create an instance - note the type mismatch (should be error)
# The comment 'ty: ignore[invalid-argument-type]' tells type checker to ignore this
new_person: Person = {
    "name": "nitish",
    "age": "35",  # ty: ignore[invalid-argument-type]  # Type error: should be int
}

# Print the person dictionary
print(new_person)
