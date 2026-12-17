#Buitin-validation
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = 'nishu'
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=4, description='A decimal value representing the cgpa of the student') # use field fun with greater than and less than value these are the constraints(gt, lt) and give the default value using default params
new_student = {'age':'32', 'email': 'abc@gmail.com'}# EmailStr giving erorr if email have no @gmail.com 
student = Student(**new_student)

print(student)
# when this object is created this is a pydantic obj to covert it into json or dict check below
student_dict = dict(student)
print(student_dict['age'])

student_json = student.model_dump_json()

print(student_json)