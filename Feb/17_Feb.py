"""
Assignment copied from: 17_Feb.pdf

17/02/2026
Assignment Name: Logic Builder
Description: Print numbers 1–50 with Fizz/Buzz logic and count occurrences
using loops and functions.

def check_number(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return n

def main():
    fizz = 0
    buzz = 0
    fizzbuzz = 0

    for i in range(1, 51):
        result = check_number(i)
        print(result)

        if result == "Fizz":
            fizz += 1
        elif result == "Buzz":
            buzz += 1
        elif result == "FizzBuzz":
            fizzbuzz += 1

    print("\nTotal Counts:")
    print("Fizz =", fizz)
    print("Buzz =", buzz)
    print("FizzBuzz =", fizzbuzz)

main()
"""


# Extracted Python code from the assignment PDF.
def check_number(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return n
