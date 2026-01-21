# PROBLEM 6: Employee Salary System (Encapsulation + Methods)

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        return self.salary * 0.10

    def total_salary(self):
        return self.salary + self.calculate_bonus()


emp = Employee("Gunvant", 50000)
print("Total Salary:", emp.total_salary())
