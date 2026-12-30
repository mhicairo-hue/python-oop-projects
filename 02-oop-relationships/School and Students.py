class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id


class School:
    def __init__(self, name, students):
        self.name = name
        self.students = students

    def display_students(self):
        print("School:", self.name)
        for student in self.students:
            print(student.name, student.student_id)


students = [
    Student("Ahmed", 101),
    Student("Asmaa", 102),
    Student("Ali", 103)
]

school = School("Future School", students)
school.display_students()