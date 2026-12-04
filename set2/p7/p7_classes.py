# Name: Joseph Ramos Molina Jr.
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: 2026-12-04


# Class representing a student
class Student:

    # Initialize student attributes
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0.0
        self.set_grade(grade)

    # Getter method to retrieve the private grade
    def get_grade(self):
        return self.__grade

    # Setter method to validate and update the private grade
    def set_grade(self, grade):
        try:
            grade = float(grade)

            if 0 <= grade <= 100:
                self.__grade = grade
                return True

            else:
                print("Invalid grade. Grade must be from 0 to 100.")
                return False

        except (ValueError, TypeError):
            print("Invalid grade. Please enter a numeric value.")
            return False

    # Method to display student information
    def display_info(self):
        print("Student ID:", self.student_id)
        print("Full Name:", self.name)
        print(f"Grade: {self.get_grade():.2f}")

    # Method to update student information
    def update_info(self, name, grade):
        if not isinstance(name, str) or not name.strip():
            print("Invalid name. Name cannot be empty.")
            return False

        if self.set_grade(grade):
            self.name = name.strip()
            print("Student information updated successfully!")
            return True

        return False

# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== STUDENT MANAGEMENT SYSTEM WITH CLASSES =====")

# Create student objects
student1 = Student("01", "Juan Cruz", 90.00)
student2 = Student("02", "Maria Santos", 85.50)
student3 = Student("03", "Pedro Reyes", 92.00)

# Display original student information
print("\n===== ORIGINAL STUDENT INFORMATION =====")

student1.display_info()
print()

student2.display_info()
print()

student3.display_info()

# Update the first student
print("\n===== UPDATE STUDENT INFORMATION =====")

student1.update_info("Juan Miguel Cruz", 95.00)

student1.display_info()

# Test an invalid grade update
print("\n===== INVALID GRADE UPDATE =====")

student1.update_info("Juan Cruz", 150)

student1.display_info()

# Test an invalid name
print("\n===== INVALID NAME UPDATE =====")

student1.update_info("", 98)

student1.display_info()

# Display all student objects
print("\n===== FINAL STUDENT INFORMATION =====")

student1.display_info()
print()

student2.display_info()
print()

student3.display_info()