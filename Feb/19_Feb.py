"""
Assignment copied from: 19_Feb.pdf

19/02/2026
Assignment Name: Student Data Manager
Description: Store data for 5 students using dictionaries, print topper, class
average, and assign grades.

students = {
    "Asha": 85,
    "Rahul": 72,
    "Meena": 91,
    "Kiran": 67,
    "Arjun": 78
}
total = 0
print("Student Grades:")
for name, marks in students.items():
    total += marks
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"
    print(name, "-", marks, "-", grade)
topper = max(students, key=students.get)
average = total / len(students)
print("\nTopper:", topper, "-", students[topper])
print("Class Average:", average)
"""


# Extracted Python code from the assignment PDF.
students = {
    "Asha": 85,
    "Rahul": 72,
    "Meena": 91,
    "Kiran": 67,
    "Arjun": 78
}
total = 0
print("Student Grades:")
for name, marks in students.items():
    total += marks
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "D"
    print(name, "-", marks, "-", grade)
topper = max(students, key=students.get)
average = total / len(students)
print("\nTopper:", topper, "-", students[topper])
print("Class Average:", average)
