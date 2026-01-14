# Attendance Processing System

students = ["A", "B", "C", "D"]
present_count = 0

for student in students:
    present = True  # assume input

    if present:
        present_count += 1

    if present_count == 3:
        print("Attendance threshold reached")
        break
