"""
Assignment copied from: 7_Feb.pdf

07-02-2026
Assignment

Simple Password Authentication

p = input("Create password: ")
if len(p) < 8:
    print("Weak password"); exit()
if not any(c.isupper() for c in p):
    print("Weak password"); exit()
if not any(c.islower() for c in p):
    print("Weak password"); exit()
if not any(c.isdigit() for c in p):
    print("Weak password"); exit()
print("Password saved!")
if input("Enter password: ") == p:
    print("Login successful")
else:
    print("Wrong password")

This program checks if the password has minimum length, uppercase, lowercase, and numbers.
The entered password is matched during login to allow or deny access.
"""


# Extracted Python code from the assignment PDF.
p = input("Create password: ")
if len(p) < 8:
    print("Weak password"); exit()
if not any(c.isupper() for c in p):
    print("Weak password"); exit()
if not any(c.islower() for c in p):
    print("Weak password"); exit()
if not any(c.isdigit() for c in p):
    print("Weak password"); exit()
print("Password saved!")
if input("Enter password: ") == p:
    print("Login successful")
else:
    print("Wrong password")
