filtered_students = list(filter(
    lambda student: student["grade"] > 4.0,
    students
))

print(filtered_students)
