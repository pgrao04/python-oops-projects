# Student Result Processing System

students = {
    "Amit": [70, 80, 90],
    "Riya": [40, 35, 60],
    "Neha": [85, 90, 88]
}

for name, marks in students.items():
    if min(marks) < 40:
        print(name, "Fail")
    else:
        average = sum(marks) / len(marks)
        print(name, "Pass | Avg:", average)
