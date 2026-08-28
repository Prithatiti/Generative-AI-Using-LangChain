from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class Student(BaseModel):
    name: str = "nitish"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(
        gt=0,
        lt=10,
        default=5,
        description="A decimal value representing the cgpa of the student",
    )


new_student = {
      "age": "32", 
      "email": "abc@gmail.com"
}

student = Student(**new_student)

student_dict = dict(student)

print(student_dict["age"])

<<<<<<< HEAD
student_json = student.model_dump_json()
=======
student_json = student.model_dump_json()
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
