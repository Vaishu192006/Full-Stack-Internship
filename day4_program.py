#1: Store and Process Student Records
students = []
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    marks = int(input("Enter Marks: "))
    student = {
        "id": sid,
        "name": name,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!")
def display_students():
    for s in students:
        print(s)
add_student()
add_student()
display_students()


#2: Search for a Record by ID or Name
students = [
    {"id": "S101", "name": "Asha", "marks": 85},
    {"id": "S102", "name": "Rahul", "marks": 90},
    {"id": "S103", "name": "Priya", "marks": 80}
]
search = input("Enter ID or Name: ").lower()
found = False
for s in students:
    if s["id"].lower() == search or s["name"].lower() == search:
        print("Student Found:", s)
        found = True
if not found:
    print("Student not found!")

#3: Sort Records by Name or Marks
students = [
    {"name": "Rahul", "marks": 75},
    {"name": "Asha", "marks": 90},
    {"name": "Priya", "marks": 85}
]
print("1. Sort by Name")
print("2. Sort by Marks")
choice = input("Enter choice: ")

if choice == "1":
    result = sorted(students, key=lambda x: x["name"])
elif choice == "2":
    result = sorted(
        students,
        key=lambda x: x["marks"],
        reverse=True )
else:
    result = []
    print("Invalid choice!")
for s in result:
    print(s)

#4: Handle Invalid Input Using Exception Handling
try:
    marks = int(input("Enter Student Marks: "))
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    print("Student Marks:", marks)
except ValueError as e:
    print("Invalid Input:", e)




#5: Practice Working with Lists and Dictionaries
students = [
    {"id": 101, "name": "Asha", "marks": 85},
    {"id": 102, "name": "Rahul", "marks": 90},
    {"id": 103, "name": "Priya", "marks": 80}
]
print("Student Records:")
for s in students:
    print("ID:", s["id"])
    print("Name:", s["name"])
    print("Marks:", s["marks"])
names = [s["name"] for s in students]
print("Student Names:", names)

#6: Read and Write Data Using Files
file = open("student.txt", "w")
file.write("S101 Asha 85\n")
file.write("S102 Rahul 90\n")
file.close()
print("Data written successfully!")
file = open("student.txt", "r")
data = file.read()
print("\nStudent Records:")
print(data)
file.close()

#Tasks:
#1. Python Collection-Based Programs
students = ["Asha", "Rahul", "Priya"]
print("List:", students)
subjects = ("Python", "Java", "C++")
print("Tuple:", subjects)
numbers = {10, 20, 20, 30}
print("Set:", numbers)
student = {
    "id": 101,
    "name": "Asha",
    "marks": 85
}
print("Dictionary:", student)
print("Student Name:", student["name"])




#2. Student/Employee Data Processing Application
students = [
    {"id": 101, "name": "Asha", "marks": 85},
    {"id": 102, "name": "Rahul", "marks": 90},
    {"id": 103, "name": "Priya", "marks": 80}
]
print("Student Records:")
for s in students:
    print(s)

total = sum(s["marks"] for s in students)
average = total / len(students)
print("Average Marks:", average)
search_id = 102
for s in students:
    if s["id"] == search_id:
        print("Search Result:", s)
sorted_students = sorted(
    students,
    key=lambda x: x["marks"],
    reverse=True
)
print("\nSorted Student Records:")
for s in sorted_students:
    print(s)


