import json


# Step 1: The Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def display(self):
        print(self.student_id, self.name, self.grade)

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# Step 2 & Step 3: The StudentManager Class (Save & Load JSON)
class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        if not self.students:
            print("No students to display.")
            return
        for student in self.students:
            student.display()

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def save_data(self):
        data = [s.to_dict() for s in self.students]
        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
            self.students = []
            for item in data:
                student = Student(
                    item["id"],
                    item["name"],
                    item["grade"]
                )
                self.students.append(student)
        except FileNotFoundError:
            print("No saved data found.")
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("The saved data is invalid.")


# Step 4: Input Validation
def add_student_from_input(manager):
    try:
        student_id = int(input("Enter ID: "))
        name = input("Enter name: ")
        grade = float(input("Enter grade: "))

        if grade < 0 or grade > 100:
            raise ValueError("Grade must be 0 to 100")

        if manager.find_student(student_id) is not None:
            raise ValueError("Student ID already exists")

        manager.add_student(Student(student_id, name, grade))
        print("Student added successfully!")
    except ValueError as e:
        print("Error:", e)


# Step 5: Searching for a Student
def search_student(manager):
    try:
        student_id = int(input("Enter Student ID: "))
        student = manager.find_student(student_id)
        if student is not None:
            student.display()
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid Student ID.")


# Added Requirement: Edit a Student Grade
def edit_grade(manager):
    try:
        student_id = int(input("Enter Student ID to edit: "))
        student = manager.find_student(student_id)

        if student is None:
            print("Student not found.")
            return

        new_grade = float(input("Enter new grade: "))
        if new_grade < 0 or new_grade > 100:
            raise ValueError("Grade must be 0 to 100")

        student.grade = new_grade
        print("Grade updated successfully!")
    except ValueError as e:
        print("Error:", e)


# Step 6 & Step 7: Main Menu & Handling Choices
def main():
    manager = StudentManager()
    manager.load_data()

    while True:
        print("\n1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Edit Student Grade")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student_from_input(manager)
        elif choice == "2":
            manager.display_students()
        elif choice == "3":
            search_student(manager)
        elif choice == "4":
            edit_grade(manager)
        elif choice == "5":
            manager.save_data()
            print("Data saved.")
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()