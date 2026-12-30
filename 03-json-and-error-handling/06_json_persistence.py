import json


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }

    def display(self):
        print(self.student_id, self.name, self.grade)


students = [
    Student(101, "Mohamed", 98),
    Student(102, "Tleen", 92),
    Student(103, "Tamim", 88)
]

data_to_save = [s.to_dict() for s in students]
with open("students_ex6.json", "w") as file:
    json.dump(data_to_save, file, indent=4)

with open("students_ex6.json", "r") as file:
    loaded_data = json.load(file)

new_students = [
    Student(item["id"], item["name"], item["grade"])
    for item in loaded_data
]

print("Loaded Student Objects:")
for s in new_students:
    s.display()