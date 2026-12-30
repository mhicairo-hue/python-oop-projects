class Department:
    def __init__(self, name):
        self.name = name


class University:
    def __init__(self, name):
        self.name = name
        self.departments = [
            Department("Computer Science"),
            Department("Information Systems"),
            Department("Artificial Intelligence")
        ]

    def display_departments(self):
        print("University:", self.name)
        for department in self.departments:
            print(department.name)


university = University("May University")
university.display_departments()