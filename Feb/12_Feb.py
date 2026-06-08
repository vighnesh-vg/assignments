"""
Assignment copied from: 12_Feb.pdf

Assignment
12-02-2026

Python Program

name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

if age < 13:
    category = "Child"
elif age <= 19:
    category = "Teenager"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior"

print("\nHello", name + "!")
print("You are a", category + ".")
print("It's great that you enjoy", hobby + "!")

Output
Enter your name: Shivani
Enter your age: 22
Enter your hobby: Painting

Hello Shivani!
You are a Adult.
It's great that you enjoy Painting!
"""


# Extracted Python code from the assignment PDF.
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

if age < 13:
    category = "Child"
elif age <= 19:
    category = "Teenager"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior"

print("\nHello", name + "!")
print("You are a", category + ".")
print("It's great that you enjoy", hobby + "!")
