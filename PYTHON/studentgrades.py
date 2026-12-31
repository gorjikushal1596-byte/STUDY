#Student grades using a dictionary
student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 90,
    "Eva": 95
}
student_grades={}
for student in student_marks:
    marks=student_marks[student]
    if marks>=90:
        student_grades[student]="A"
    elif marks>=80:
        student_grades[student]="B"
    elif marks>=70:
        student_grades[student]="C"
    elif marks>=60:
        student_grades[student]="D"
    else:
        student_grades[student]="F"
print(student_grades)        