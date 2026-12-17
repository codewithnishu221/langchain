from pydantic import BaseModel
from typing import Optional
class Student(BaseModel):
    # name: str # simple way to define the datatype
    #default value field
    name: str = 'nishu'#set the default value when no values comes via input
    #Optional field
    age: Optional[int] = None # we must need to ste this defualt value otheriwse it will not work , if the input value not presant then this value will be use

# new_student = {'name': 'nishu'}#simple way
# new_student = {'name': 32}# this will give an error , advantage of using pydantic not in Typeddict
#-------------------------------
# new_student = {'age': 28} #no input aviable use the defualt value check above
#-------------------------------
#if we are sending str in place of the int value into variable themn pydantic behind the secen its converted str to int that called - Coerce
new_student = {'age': '28'}

student = Student(**new_student)

print(student)
