#typeDict is basically used for to define the dictionary into python and strictly to help code editors (IDEs) provide autocomplete and allow static type checkers (like mypy or Pyright) to catch bugs before you run your code
from typing import TypedDict

class Person(TypedDict):
     name: str
     age: int

new_person: Person = {'name': 'nks', 'age':'35'}
print(new_person)

new_person2: Person = {'name':'testageWithStr', 'age':'35'}#typedDict help to show you, not to prevant used another datatype value into field 
print(new_person2) #this run without any error
