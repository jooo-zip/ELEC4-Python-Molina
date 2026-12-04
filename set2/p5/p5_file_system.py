# Name: Joseph Ramos Molina Jr.
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: 2026-12-04

from pathlib import Path

# Locate the student records file
FILE_NAME = Path(__file__).resolve().parent / "students.txt"


# Function to load existing student records
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line:
                    student_id, name, course_section, average = line.split("|")

                    student = {
                        "id": student_id,
                        "name": name,
                        "course_section": course_section,
                        "average": float(average)
                    }

                    students.append(student)

        print("Student records loaded successfully!")

    except FileNotFoundError:
        print("No existing student records found.")
        print("Starting with an empty list.")

    return students

# Function to add and save a student record
def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    # Check for duplicate student IDs
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Full Name: ").strip()
    course_section = input("Enter Course/Section: ").strip()

    # Validate student information
    if not student_id or not name or not course_section:
        print("Student information cannot be empty.")
        return

    if "|" in student_id or "|" in name or "|" in course_section:
        print("The pipe symbol is not allowed.")
        return

    # Validate the general average
    while True:
        try:
            average = float(input("Enter General Average: "))

            if 0 <= average <= 100:
                break

            print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")

    # Create a student dictionary
    student = {
        "id": student_id,
        "name": name,
        "course_section": course_section,
        "average": average
    }

    # Save the student record to the text file
    try:
        with open(FILE_NAME, "a", encoding="utf-8") as file:
            file.write(
                f"{student_id}|{name}|{course_section}|{average:.2f}\n"
            )

        students.append(student)
        print("Student record saved successfully!")

    except OSError:
        print("Error: Unable to save the student record.")


    # Function to display all student records
def display_students(students):
    print("\n===== STUDENT RECORDS =====")

    # Check if there are existing records
    if not students:
        print("No student records available.")
        return

    # Display table headings
    print("-" * 80)
    print(f"{'Student ID':<15}{'Full Name':<30}{'Course/Section':<20}{'Average':>15}")
    print("-" * 80)

    # Display each student record
    for student in students:
        print(
            f"{student['id']:<15}"
            f"{student['name']:<30}"
            f"{student['course_section']:<20}"
            f"{student['average']:>15.2f}"
        )

    print("-" * 80)
    print("Total Students:", len(students))

# Function to search for a student by ID
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    # Search for a matching student ID
    for student in students:
        if student["id"] == student_id:
            print("\nStudent found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course_section"])
            print(f"General Average: {student['average']:.2f}")
            return

    # Display a message if no matching student exists
    print("Student record not found.")

# Function to save all student records
def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|"
                f"{student['name']}|"
                f"{student['course_section']}|"
                f"{student['average']:.2f}\n"
            )
    # Function to update an existing student record
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:

            # Display current student information
            print("\nCurrent Student Information")
            print("Full Name:", student["name"])
            print("Course/Section:", student["course_section"])
            print(f"General Average: {student['average']:.2f}")

            # Accept updated information
            print("\nEnter Updated Information")

            name = input("Enter Full Name: ").strip()
            course_section = input("Enter Course/Section: ").strip()

            # Validate the updated information
            if not name or not course_section:
                print("Student information cannot be empty.")
                return

            if "|" in name or "|" in course_section:
                print("The pipe symbol is not allowed.")
                return

            # Validate the general average
            while True:
                try:
                    average = float(input("Enter General Average: "))

                    if 0 <= average <= 100:
                        break

                    print("Average must be between 0 and 100.")

                except ValueError:
                    print("Invalid input. Please enter a number.")

            # Keep a copy of the original information
            original_student = student.copy()

            # Update the student dictionary
            student["name"] = name
            student["course_section"] = course_section
            student["average"] = average

            # Save the updated records
            try:
                save_students(students)
                print("Student record updated successfully!")

            except OSError:
                student.update(original_student)
                print("Error: Unable to save updated records.")

            return

    print("Student record not found.")

# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== STUDENT INFORMATION FILE SYSTEM =====")

# Load existing student records
students = load_students()

# Display the menu until the user chooses to exit
while True:
    print("\n===== MAIN MENU =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student(students)

    elif choice == "2":
        display_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Please select from 1 to 5.")