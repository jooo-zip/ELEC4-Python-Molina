# Name: Joseph Ramos Molina Jr.
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: 2026-12-04


# Parent class representing a person
class Person:

    # Initialize common attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to introduce a person
    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")

# Child class representing a student
class Student(Person):

    # Initialize inherited and student-specific attributes
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    # Override the introduce method of the parent class
    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")
        print(f"I am a {self.course} student.")
        print(f"My section is {self.section}.")

# Child class representing a teacher
class Teacher(Person):

    # Initialize inherited and teacher-specific attributes
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the introduce method of the parent class
    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")
        print("I am a teacher.")
        print(f"I teach {self.subject}.")

# Main program
print("Programmer: Joseph Ramos Molina Jr.")
print("Section: IV-BSIT B")
print("\n===== INHERITANCE AND POLYMORPHISM =====")

# Create a Person object
person1 = Person("Juan Cruz", 21)

# Create a Student object
student1 = Student("Maria Santos", 21, "BSIT", "IV-BSIT B")

# Create a Teacher object
teacher1 = Teacher("Alex Reyes", 35, "Python Programming")

# Display the Person introduction
print("\n===== PERSON INTRODUCTION =====")

person1.introduce()

# Display the Student introduction
print("\n===== STUDENT INTRODUCTION =====")

student1.introduce()

# Display the Teacher introduction
print("\n===== TEACHER INTRODUCTION =====")

teacher1.introduce()