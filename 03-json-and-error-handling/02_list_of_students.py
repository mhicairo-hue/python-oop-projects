class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def display(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.grade}")


students = [
    Student(101, "Mohamed", 98),
    Student(102, "Tleen", 92),
    Student(103, "Tamim", 88),
    Student(104, "Asmaa", 95),
    Student(105, "Ahmed", 84)
]

for student in students:
    student.display()