class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade


students = [
    Student(101, "Mohamed", 98),
    Student(102, "Tleen", 92),
    Student(103, "Tamim", 88)
]

try:
    search_id = int(input("ID: "))
    found_student = None

    for student in students:
        if student.student_id == search_id:
            found_student = student
            break

    if found_student is not None:
        print(f"Name: {found_student.name}, Grade: {found_student.grade}")
    else:
        print("Student not found.")
except ValueError:
    print("Invalid ID. Please enter a number.")