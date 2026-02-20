import json
import os
from datetime import datetime


class StudentManagementSystem:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.filename):
            return {}

        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except:
            return {}

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("❌ Student ID already exists!")
            return

        try:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            branch = input("Enter Branch: ")
            marks = float(input("Enter Marks: "))
        except ValueError:
            print("❌ Invalid input! Age must be integer and Marks must be number.")
            return

        self.students[student_id] = {
            "name": name,
            "age": age,
            "branch": branch,
            "marks": marks,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.save_students()
        print("✅ Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        for sid, details in self.students.items():
            print("\n--------------------------")
            print(f"Student ID: {sid}")
            for key, value in details.items():
                print(f"{key}: {value}")

    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        if student_id in self.students:
            print("\nStudent Found:")
            for key, value in self.students[student_id].items():
                print(f"{key}: {value}")
        else:
            print("❌ Student not found!")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        if student_id in self.students:
            del self.students[student_id]
            self.save_students()
            print("✅ Student deleted successfully!")
        else:
            print("❌ Student not found!")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        if student_id not in self.students:
            print("❌ Student not found!")
            return

        try:
            name = input("Enter New Name: ")
            age = int(input("Enter New Age: "))
            branch = input("Enter New Branch: ")
            marks = float(input("Enter New Marks: "))
        except ValueError:
            print("❌ Invalid input!")
            return

        self.students[student_id].update({
            "name": name,
            "age": age,
            "branch": branch,
            "marks": marks
        })

        self.save_students()
        print("✅ Student updated successfully!")

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                print("👋 Exiting...")
                break
            else:
                print("❌ Invalid choice!")


if __name__ == "__main__":
    system = StudentManagementSystem()
    system.menu()
