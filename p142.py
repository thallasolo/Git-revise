students = [
    {"name": "Solomon", "age": 22, "cgpa": 8.7},
    {"name": "Bhavesh", "age": 25, "cgpa": 7.9},
    {"name": "Niraj", "age": 22, "cgpa": 9.1},
    {"name": "Ravi", "age": 24, "cgpa": 8.2}
]
above_8  = []
count = 0
high_cgpa = 0
top = None
total = 0
for n in students:
    print(n["name"],n["cgpa"])
for n in students:
    if n["cgpa"] >= 8:
        above_8.append(n)

print(above_8)

for n in students:
    if n["age"]  == 22:
        count += 1

print(count)

for n in students:
    if n["cgpa"] > high_cgpa:
        high_cgpa = n["cgpa"]
        top = n

print(top["name"],high_cgpa)
for n in students:
    total += n["cgpa"]

Average = total / len(students)
print(round(Average,2))