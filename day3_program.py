#9. Practical Programs
#9.1 Create a Student Class
#Program:
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
s1 = Student("Vaishnavi", 101, 90)
s1.display()

#9.2 Create an Employee Class
#Program:
class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    def display(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
e1 = Employee("Rahul", 101, 25000)
e1.display()

#10. Student Management Console Application Using OOP
#Program:
from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name):
        self.name = name       
    @abstractmethod
    def display_details(self):
        pass
class Student(Person):
    def __init__(self, roll_no, name, course, marks):
        super().__init__(name)
        self.roll_no = roll_no     
        self._course = course      
        self.__marks = marks       

    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")

    def display_details(self):
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Course:", self._course)
        print("Marks:", self.get_marks())
def update_details(self, name, course, marks):
        self.name = name
        self._course = course
        self.set_marks(marks)


class ScholarshipStudent(Student):
    def display_details(self):
        print("Scholarship Student")
        super().display_details()

class StudentManagement:
    def __init__(self):
        self.students = []
    def add_student(self):
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))
        print("1. Regular Student")
        print("2. Scholarship Student")
        choice = input("Select Student Type: ")
        if choice == "1":
            student = Student(roll, name, course, marks)
        elif choice == "2":
            student = ScholarshipStudent(
                roll, name, course, marks
            )
        else:
            print("Invalid student type!")
            return
        self.students.append(student)
        print("Student Added Successfully!")


    def display_students(self):
        if not self.students:
            print("No Student Records Found!")
            return
        for student in self.students:
            print("----------------------")
            student.display_details()

    def search_student(self):
        roll = int(input("Enter Roll Number: "))
        for student in self.students:
            if student.roll_no == roll:
                student.display_details()
                return
        print("Student Not Found!")

    def update_student(self):
        roll = int(input("Enter Roll Number: "))
        for student in self.students:
            if student.roll_no == roll:
                name = input("Enter New Name: ")
                course = input("Enter New Course: ")
                marks = float(input("Enter New Marks: "))
                student.update_details(
                    name, course, marks
                )
                print("Student Updated Successfully!")
                return
        print("Student Not Found!")

    def delete_student(self):
        roll = int(input("Enter Roll Number: "))
        for student in self.students:
            if student.roll_no == roll:
                self.students.remove(student)
                print("Student Deleted Successfully!")
                return
        print("Student Not Found!")

app = StudentManagement()
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter Your Choice: ")
    if choice == "1":
        app.add_student()
    elif choice == "2":
        app.display_students()
    elif choice == "3":
        app.search_student()
    elif choice == "4":
        app.update_student()
    elif choice == "5":
        app.delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")






