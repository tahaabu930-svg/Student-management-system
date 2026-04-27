import json
import os

FILE_NAME = "students.json"

# Load students data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save students data
def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# Add student
def add_student(students):
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    branch = input("Enter Branch: ")
    marks = input("Enter Marks: ")

    student = {
        "Name": name,
        "Roll": roll,
        "Branch": branch,
        "Marks": marks
    }

    students.append(student)
    save_data(students)
    print("Student Added Successfully!\n")

# View all students
def view_students(students):
    if not students:
        print("No student records found.\n")
        return

    print("\n--- Student Records ---")
    for student in students:
        print(student)
    print()

# Search student
def search_student(students):
    roll = input("Enter Roll Number to Search: ")

    for student in students:
        if student["Roll"] == roll:
            print("Student Found:")
            print(student)
            return

    print("Student Not Found.\n")

# Delete student
def delete_student(students):
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            save_data(students)
            print("Student Deleted Successfully!\n")
            return

    print("Student Not Found.\n")

# Main program
def main():
    students = load_data()

    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!\n")

main()
