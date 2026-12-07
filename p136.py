marks = (78, 92, 65, 88, 73)
new = ()
highest = []
lowest = []
count = 0
max = marks[0]
min = marks[0]
for n in marks:
    if n > max:
        max = n
        highest.append(n)
print(highest)
for n in marks:
    if n < min:
        min = n
        lowest.append(n)
print(lowest)
total = sum(marks)
print(total)
for n in marks:
    if n > 75:
        count += 1
print(count)
for n in marks:
    if n > 80:
        new.append(n)