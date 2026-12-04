# Name: Joseph Ramos Molina Jr.
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: 2026-12-04


# Base case: Return 1 when n is 0 or 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

   # Base case: Return 0 when n is 0 and 1 when n is 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2) 


# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== RECURSION TOOLKIT =====")

# Temporary test for Fibonacci
print("\n===== FIBONACCI =====")

n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Please enter a non-negative integer.")

elif n > 30:
    print("Please enter a number from 0 to 30.")

else:
    print(f"Fibonacci number at index {n}: {fibonacci(n)}")

    print(f"First {n} terms of the Fibonacci sequence:")

    for i in range(n):
        print(fibonacci(i), end=" ")

    print()