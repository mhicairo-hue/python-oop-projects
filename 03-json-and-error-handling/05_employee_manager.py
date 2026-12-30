class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary


class EmployeeManager:
    def __init__(self, employees):
        self.employees = employees

    def find_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                return emp
        return None

    def average_salary(self):
        if not self.employees:
            return 0
        total = sum(emp.salary for emp in self.employees)
        return total / len(self.employees)


employees = [
    Employee(1, "Mohamed", 10000),
    Employee(2, "Tleen", 8000),
    Employee(3, "Tamim", 9000)
]

manager = EmployeeManager(employees)

try:
    search_id = int(input("Enter Employee ID to search: "))
    emp = manager.find_employee(search_id)
    if emp is not None:
        print(f"Found: {emp.name} - Salary: {emp.salary}")
    else:
        print("Employee not found.")
except ValueError:
    print("Invalid Employee ID.")

print(f"Average Salary: {manager.average_salary():.2f}")