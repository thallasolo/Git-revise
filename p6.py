count = int(input("Enter the no of students: "))
student_marks= []
for i in range(count):
    marks = int(input("Enter each marks: "))
    student_marks.append(marks)
print(student_marks)

total = 0
max_marks = student_marks[0]
min_marks = student_marks[0]

for student in student_marks:
    if student > max_marks:
      max_marks = student
    if student < min_marks:
       min_marks = student
    total += student
average = total / len(student_marks4)
print("Highest Marks: ",max_marks)
print("Lowest Marks: ",min_marks)
print("Total :",total)
print("Average :",average)
