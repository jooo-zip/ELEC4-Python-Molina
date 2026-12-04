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

# Create objects from different classes
person1 = Person("Juan Cruz", 21)
student1 = Student("Maria Santos", 21, "BSIT", "IV-BSIT B")
teacher1 = Teacher("Alex Reyes", 35, "Python Programming")

# Store different objects in one list
people = [person1, student1, teacher1]

# Demonstrate polymorphism
print("\n===== POLYMORPHISM DEMONSTRATION =====")

for person in people:
    print(f"\n===== {type(person).__name__.upper()} INTRODUCTION =====")
    person.introduce()

print("\n===== END OF PROGRAM =====")


# Explanation:
# This program demonstrates inheritance because the Student and Teacher
# classes inherit common attributes and methods from the Person class.
# Both child classes use super().__init__() to initialize their name and age.
# Each child class overrides the introduce() method to display its own
# specific information.
# Polymorphism is demonstrated by placing different objects in one list
# and calling the same introduce() method using a loop.
# Although the same method is called, each object produces a different
# introduction based on its class.