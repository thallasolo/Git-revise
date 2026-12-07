sales = ["apple", "banana", "apple", "mango", "banana", "apple", "mango", "mango"]

counts = {}

for fruit in sales:
    if fruit in counts:
        counts[fruit] += 1
    else:
        counts[fruit] = 1

print(counts)
max_fruit = None
max_count = 0

for fruit in counts:
    if counts[fruit ]  > max_count:
        max_count = counts[fruit]
        max_fruit = fruit

print(max_fruit,max_count)
total = sum(counts.values())
print(total)
popular = {}
for fruit in counts:
    if counts[fruit] >= 2:
     popular[fruit] = counts[fruit]

print(popular)