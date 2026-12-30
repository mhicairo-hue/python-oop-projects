class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Company:
    def __init__(self, employees):
        self.employees = employees

    def total_salaries(self):
        return sum(employee.salary for employee in self.employees)


employees = [
    Employee("Ahmed", 10000),
    Employee("Asmaa", 8000),
    Employee("Ali", 7000)
]

company = Company(employees)
print("Total Salaries:", company.total_salaries())