from functools import reduce

total_age = reduce(
    lambda total, student: total + student["age"],
    filtered_students,
    0
)

average_age = total_age / len(filtered_students)

print(average_age)
