#Add new student to list of dictionary
from os import name


student_data=[
    {'name': "Alice", "age": 20, "grade": "A"},
    {'name': "Bob", "age": 22, "grade": "B"},
]
def add_student(name, age, grade):
    new_student = {"name": name, "age": age, "grade": grade}
    student_data.append(new_student)
add_student("Charlie", 21, "C")
print(student_data)    