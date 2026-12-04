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

# Class representing an academic subject
class Subject:

    # Initialize subject attributes
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    # Method to display subject information
    def display_info(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)

# Class representing a section
class Section:

    # Initialize section attributes
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Method to add a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Method to display section and student information
    def display_students(self):
        print("Section:", self.section_name)

        self.subject.display_info()

        print("Total Students:", len(self.students))

        print("\n===== STUDENT LIST =====")

        if not self.students:
            print("No students in this section.")
            return

        for student in self.students:
            student.display_info()
            print()

# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== STUDENT MANAGEMENT SYSTEM WITH CLASSES =====")

# Create a subject object
subject1 = Subject("ELEC 4", "Python Programming")

# Create a section object
section1 = Section("IV-BSIT B", subject1)

# Create three student objects
student1 = Student("01", "Juan Cruz", 90.00)
student2 = Student("02", "Maria Santos", 85.50)
student3 = Student("03", "Pedro Reyes", 92.00)

# Add student objects to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Display original section and student information
print("\n===== ORIGINAL SECTION INFORMATION =====")

section1.display_students()

# Update the first student
print("\n===== UPDATE STUDENT INFORMATION =====")

print("Previous Name:", student1.name)
print(f"Previous Grade: {student1.get_grade():.2f}")

student1.update_info("Juan Miguel Cruz", 95.00)

print("Updated Name:", student1.name)
print(f"Updated Grade: {student1.get_grade():.2f}")

# Test invalid grade above 100
print("\n===== INVALID GRADE TEST =====")

print("Attempted Grade: 150")
student1.set_grade(150)
print(f"Current Grade: {student1.get_grade():.2f}")

# Test negative grade
print("\n===== NEGATIVE GRADE TEST =====")

print("Attempted Grade: -10")
student1.set_grade(-10)
print(f"Current Grade: {student1.get_grade():.2f}")

# Test non-numeric grade
print("\n===== NON-NUMERIC GRADE TEST =====")

print("Attempted Grade: abc")
student1.set_grade("abc")
print(f"Current Grade: {student1.get_grade():.2f}")

# Display final section and student information
print("\n===== UPDATED SECTION INFORMATION =====")

section1.display_students()

print("===== END OF PROGRAM =====")