numbers = [12, 5, 8, 21, 4, 17]
even = []
total = 0
print(numbers[1])
print(numbers[3:])
for n in numbers:
    if n % 2 == 0:
      even.append(n)

print(even)
total = sum(even)
print(total)
numbers.copy()
count = len(numbers)
print(count)