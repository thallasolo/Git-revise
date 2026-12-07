students = {
    "ram": [85, 90, 78],
    "shyam": [72, 88, 95],
    "hari": [91, 65, 80]
}

average_stud = {}
topper = None
high = 0

for student in students:
    print(student, students[student])

    total = sum(students[student])
    Average = total / len(students[student])
    print(Average)

    if Average > high:
        high = Average
        topper = student

    if Average >= 80:
        average_stud[student] = Average

print(topper, high)
print(average_stud)