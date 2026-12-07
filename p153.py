students = {
    "ram": {"math": 85, "science": 90},
    "shyam": {"math": 72, "science": 78},
    "hari": {"math": 91, "science": 65}
}

good_at_math = {}

topper = None
highest = 0

for student in students:
    print(student)
    print(students[student]["math"])

    if students[student]["math"] >= 80:
        good_at_math[student] = students[student]["math"]

    if students[student]["math"] > highest:
        highest = students[student]["math"]
        topper = student

print(topper, highest)
print(good_at_math)