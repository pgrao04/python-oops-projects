# PROBLEM 3: Student Result System (Object State)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def result(self):
        if min(self.marks) >= 40:
            return "Pass"
        return "Fail"


s1 = Student("Amit", [60, 70, 80])
print(s1.name, s1.result(), s1.average())
