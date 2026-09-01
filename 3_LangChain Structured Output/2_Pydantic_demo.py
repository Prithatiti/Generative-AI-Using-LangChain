"""
File: 2_Pydantic_demo.py
Module: 3_LangChain Structured Output
Purpose: Demonstrates Pydantic models for data validation and serialization
Description: This script shows how to use Pydantic BaseModel for runtime
             data validation, type checking, and structured schema definition.

Key Concepts:
- Pydantic: Data validation library with runtime type checking
- BaseModel: Base class for creating structured models
- Field: Define field with validation rules and descriptions
- Optional: Fields that may not be provided
- Serialization: Convert model to dict or JSON

"""

# Import required classes from pydantic
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


# Define a Student model using Pydantic BaseModel
class Student(BaseModel):
    # name with default value
    name: str = "nitish"

    # Optional age (can be None)
    age: Optional[int] = None

    # Email field with built-in email validation
    email: EmailStr

    # CGPA with validation rules and description
    cgpa: float = Field(
        gt=0,  # Greater than 0
        lt=10,  # Less than 10
        default=5,  # Default value
        description="A decimal value representing the cgpa of the student",
    )


# Create student from dictionary
# Note: Age is string but will be converted to int by Pydantic
new_student = {
    "age": "32",  # Will be converted from string to int
    "email": "abc@gmail.com",  # Email will be validated
}

# Instantiate the Student model with automatic validation
student = Student(**new_student)

# Convert model instance to dictionary
student_dict = dict(student)

# Access individual field
print(student_dict["age"])

# Serialize model to JSON string
student_json = student.model_dump_json()
