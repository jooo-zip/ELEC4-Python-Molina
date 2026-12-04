
# ELEC 4 - Python Programming

## Student Information
- **Name:** JOSEPH RAMOS MOLINA JR.
- **Section:** IV-BSIT B
- **Course:** ELEC 4 - Python Programming
- **Instructor:** Carl Gustaf Patrik B. Ferrer

## Project Description
This repository contains my individual Python programming activities for ELEC 4.

The activities cover different Python concepts, including functions, modules, lists, sets, exception handling, file handling, recursion, classes, inheritance, and polymorphism.

## Set 1 - Python Basics
- [P1: Student Grade Calculator](set1/p1/) - A menu-driven program that accepts student grades, validates input, calculates the average, highest and lowest grades, and determines pass/fail status.
- [P2: Custom Module - student_utils](set1/p2/) - A Python program that uses a custom module to calculate the average, highest and lowest grades, and pass/fail status. It also uses the built-in datetime module to show when the report was generated.
- [P3: Student Record Manager](set1/p3/) - A menu-driven Python program that uses lists and sets to add, remove, search, and display student names while preventing duplicate entries.
- [P4: Safe Menu Program](set1/p4/) - A menu-driven Python program that performs division and reads text files while safely handling invalid inputs, division by zero, missing files, and invalid menu selections.


## Set 2 - Advanced Python
- [P5: Student Information File System](set2/p5/) - A menu-driven Python program that uses file handling to add, display, search, and update student records. Student information is permanently saved in a text file.
- [P6: Recursion Toolkit](set2/p6/) - A menu-driven Python program that uses recursive functions to calculate factorials, generate Fibonacci numbers, compute the sum of numbers, and search for a target value in a list.
- [P7: Student Management System with Classes](set2/p7/) - A Python program that demonstrates object-oriented programming using Student, Subject, and Section classes, including encapsulation, grade validation, and student information updates.
- [P8: Inheritance and Polymorphism](set2/p8/) - A Python program that demonstrates inheritance, method overriding, and polymorphism using a Person parent class and Student and Teacher child classes.


## How to Run the Programs

### P1 - Student Grade Calculator

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set1/p1/p1_grade_calculator.py
```

4. Select an option from the menu:
   - 1 - Enter Student Grades
   - 2 - View Grade Results
   - 3 - Exit


### P2 - Custom Module: student_utils

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set1/p2/p2_main.py
```

4. Enter three student grades when prompted.
5. The program will display the average, highest grade, lowest grade, pass/fail status, and date and time the report was generated.

**Files used:**
- `student_utils.py` - Contains the four reusable grade calculation functions.
- `p2_main.py` - Accepts user input, imports the functions, and displays the grade report.


### P3 - Student Record Manager

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set1/p3/p3_record_manager.py
```

4. Choose an option from the menu:
   - 1 - Add Student
   - 2 - Remove Student
   - 3 - Search Student
   - 4 - Display All Students
   - 5 - Exit

The program stores student names in a list and uses a set to prevent duplicate entries. It supports case-insensitive name checking, partial-name searching, and alphabetical display of students.


### P4 - Safe Menu Program

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

    py set1/p4/p4_exceptions.py

4. Choose an option from the menu:
   - 1 - Divide Two Numbers
   - 2 - Open a File
   - 3 - Exit

For Option 1, enter two numbers to perform division.

For Option 2, enter a file path to read its contents. To test the provided sample file, enter `set1/p4/sample.txt`.

The program uses try, except, else, and finally to handle exceptions. It catches ValueError, ZeroDivisionError, FileNotFoundError, and other file-related exceptions.

### P5 - Student Information File System

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set2/p5/p5_file_system.py
```

4. Choose an option from the menu:
   - 1 - Add Student
   - 2 - Display All Students
   - 3 - Search Student by ID
   - 4 - Update Student Information
   - 5 - Exit

The program stores student records containing the student ID, full name, course/section, and general average.

It uses read, write, and append modes to manage student records in a text file. It also handles missing files, invalid inputs, and duplicate student IDs.

Student records remain saved even after closing and reopening the program.

**Files used:**
- `p5_file_system.py` - Contains the main program and student record management functions.
- `students.txt` - Stores the student records generated by the program.

### P6 - Recursion Toolkit

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set2/p6/p6_recursion.py
```

4. Choose an option from the menu:
   - 1 - Factorial
   - 2 - Fibonacci
   - 3 - Sum of Numbers
   - 4 - Recursive Search
   - 5 - Exit

For Option 1, enter a non-negative integer to calculate its factorial.

For Option 2, enter a non-negative integer to display the Fibonacci number at that index and the first n terms of the sequence. The sequence starts at index 0.

For Option 3, enter a non-negative integer to calculate the sum of numbers from 1 to n.

For Option 4, enter items separated by spaces, followed by the target value to search for. The program returns True if the target is found and False otherwise.

The program uses recursive functions with base cases and recursive calls instead of loops inside the four recursive functions.

It also uses exception handling and input validation to prevent invalid inputs and excessive recursion.

**Input limits:**
- Factorial: 0 to 500
- Fibonacci: 0 to 30
- Sum of Numbers: 0 to 500
- Recursive Search: Maximum of 500 items

### P7 - Student Management System with Classes

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set2/p7/p7_classes.py
```

4. Observe the original section, subject, and student information.
5. Observe the successful update of the first student's name and grade.
6. Observe how the program rejects invalid, negative, and non-numeric grades.
7. View the updated section information.

The program demonstrates object-oriented programming using three related classes:

- `Student` - Stores and manages student information and grades.
- `Subject` - Stores and displays subject information.
- `Section` - Groups student objects and associates them with a subject object.

The Student class uses a private grade attribute with getter and setter methods to demonstrate encapsulation.

The program validates grades from 0 to 100 and prevents invalid grades from changing the existing valid grade.

It also demonstrates how updating a Student object reflects the changes when displaying information through the Section object.

The program uses predefined sample records to demonstrate the required OOP concepts.

### P8 - Inheritance and Polymorphism

1. Make sure Python is installed.
2. Open a terminal in the repository's root folder.
3. Run the following command:

```powershell
py set2/p8/p8_inheritance.py
```

4. Observe the introduction of the Person object.
5. Observe the introduction of the Student object, including its course and section.
6. Observe the introduction of the Teacher object, including the subject being taught.

The program demonstrates inheritance and polymorphism using three related classes:

- `Person` - The parent class containing common attributes such as name and age and an introduce() method.
- `Student` - A child class that inherits from Person and adds course and section attributes.
- `Teacher` - A child class that inherits from Person and adds a subject attribute.

Both child classes use super().__init__() to initialize their inherited attributes and override the introduce() method to provide their own introductions.

Polymorphism is demonstrated by storing objects of different classes in one list and calling the same introduce() method through a loop.

The source code also contains a five-sentence explanation of how inheritance and polymorphism are demonstrated in the program.

## Screenshots

### P1 - Student Grade Calculator

**Passing Result**

![P1 Passing Result](set1/p1/screenshots/p1_passing_result.png)

**Failing Result**

![P1 Failing Result](set1/p1/screenshots/p1_failing_result.png)

**Input Validation**

![P1 Input Validation](set1/p1/screenshots/p1_input_validation.png)

### P2 - Custom Module: student_utils

**Passing Result**

![P2 Passing Result](set1/p2/screenshots/p2_passing_result.png)

**Failing Result**

![P2 Failing Result](set1/p2/screenshots/p2_failing_result.png)

### P3 - Student Record Manager

**Adding Students and Duplicate Prevention**

![P3 Add and Duplicate Prevention](set1/p3/screenshots/p3_add_duplicate.png)

**Searching Student Records**

![P3 Search Student](set1/p3/screenshots/p3_search.png)

**Removing and Displaying Student Records**

![P3 Remove and Display](set1/p3/screenshots/p3_remove_display.png)


### P4 - Safe Menu Program

**Successful Operations**

![P4 Successful Operations](set1/p4/screenshots/p4_successful_operations.png)

**Invalid Numerical Input**

![P4 ValueError](set1/p4/screenshots/p4_invalid_number.png)

**Division by Zero**

![P4 ZeroDivisionError](set1/p4/screenshots/p4_division_by_zero.png)

**File Not Found**

![P4 FileNotFoundError](set1/p4/screenshots/p4_file_not_found.png)

**Invalid Menu Selection**

![P4 Invalid Menu](set1/p4/screenshots/p4_invalid_menu.png)

### P5 - Student Information File System

**Missing File Handling**

![P5 Missing File](set2/p5/screenshots/p5_missing_file.png)

**Input Validation**

![P5 Input Validation](set2/p5/screenshots/p5_input_validation.png)

**Saving Student Records**

![P5 Saved Records](set2/p5/screenshots/p5_records_saved.png)

**Persistent Data Storage**

![P5 Persistent Storage](set2/p5/screenshots/p5_persistent_storage.png)

**Searching Student Records**

![P5 Search Student](set2/p5/screenshots/p5_search_student.png)

**Updating Student Information**

![P5 Update Student](set2/p5/screenshots/p5_update_student.png)


### P6 - Recursion Toolkit

**Factorial**

![P6 Factorial](set2/p6/screenshots/p6_factorial.png)

**Fibonacci Sequence**

![P6 Fibonacci](set2/p6/screenshots/p6_fibonacci.png)

**Sum of Numbers**

![P6 Sum of Numbers](set2/p6/screenshots/p6_sum_numbers.png)

**Successful Recursive Search**

![P6 Search Found](set2/p6/screenshots/p6_search_found.png)

**Unsuccessful Recursive Search**

![P6 Search Not Found](set2/p6/screenshots/p6_search_not_found.png)

**Input Validation**

![P6 Input Validation](set2/p6/screenshots/p6_input_validation.png)

### P7 - Student Management System with Classes

**Original Section and Student Information**

![P7 Original Information](set2/p7/screenshots/p7_original_information.png)

**Successful Student Information Update**

![P7 Student Update](set2/p7/screenshots/p7_student_update.png)

**Grade Validation and Encapsulation**

![P7 Grade Validation](set2/p7/screenshots/p7_grade_validation.png)

**Updated Section and Student Information**

![P7 Updated Information](set2/p7/screenshots/p7_updated_information.png)

### P8 - Inheritance and Polymorphism

**Inheritance and Polymorphism Demonstration**

![P8 Polymorphism](set2/p8/screenshots/p8_polymorphism.png)