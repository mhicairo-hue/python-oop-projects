from abc import ABC, abstractmethod


class Course(ABC):
    def __init__(self, course_name):
        self.course_name = course_name

    @abstractmethod
    def calculate_grade(self):
        pass

    def show_course_name(self):
        print(f"Course Name: {self.course_name}")


class TheoryCourse(Course):
    def __init__(self, course_name, exam_grade, assignment_grade):
        super().__init__(course_name)
        self.exam_grade = exam_grade
        self.assignment_grade = assignment_grade

    def calculate_grade(self):
        return (self.exam_grade * 0.70) + (self.assignment_grade * 0.30)


class PracticalCourse(Course):
    def __init__(self, course_name, practical_grade, project_grade):
        super().__init__(course_name)
        self.practical_grade = practical_grade
        self.project_grade = project_grade

    def calculate_grade(self):
        return (self.practical_grade * 0.40) + (self.project_grade * 0.60)


theory = TheoryCourse("Python", 80, 90)
practical = PracticalCourse("Robotics", 85, 95)
print(theory.calculate_grade())
print(practical.calculate_grade())