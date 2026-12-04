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

# Base case: Return 0 when n is 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)

# Base cases: Return False if the list is empty,
# or return True if the first item matches the target.
# Recursive call: Search the remaining items in the list.
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)

# Function to accept and validate a non-negative integer
def get_valid_number(maximum):
    while True:
        try:
            n = int(input("Enter a non-negative integer: "))

            if n < 0:
                print("Please enter a non-negative integer.")

            elif n > maximum:
                print(f"Please enter a number from 0 to {maximum}.")

            else:
                return n

        except ValueError:
            print("Invalid input. Please enter a whole number.")

# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== RECURSION TOOLKIT =====")

while True:
    print("\n===== MAIN MENU =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Recursive Search")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("\n===== FACTORIAL =====")

        n = get_valid_number(500)

        print(f"Factorial of {n}: {factorial(n)}")

    elif choice == "2":
        print("\n===== FIBONACCI =====")

        n = get_valid_number(30)

        print(f"Fibonacci number at index {n}: {fibonacci(n)}")
        print(f"First {n} terms of the Fibonacci sequence:")

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "3":
        print("\n===== SUM OF NUMBERS =====")

        n = get_valid_number(500)

        print(f"Sum of numbers from 1 to {n}: {sum_numbers(n)}")

    elif choice == "4":
        print("\n===== RECURSIVE SEARCH =====")

        user_input = input("Enter items separated by spaces: ")
        items = user_input.split()

        if len(items) > 500:
            print("Please enter no more than 500 items.")
            continue

        target = input("Enter the target value: ").strip()

        print("Items:", items)

        result = search(items, target)

        print("Search Result:", result)

        if result:
            print("Target value found in the list.")
        else:
            print("Target value not found in the list.")

    elif choice == "5":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Please select from 1 to 5.")