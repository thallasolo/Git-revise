numbers = [1,2,3,4,5,6,7,8,9,10]
new = numbers.copy()
new1 = [11,12,13,14,15]
new.extend(new1)
print(numbers)
print(new)

numbers = []
total = int(input("Enter the numbers: "))

for i in range(total):
    values = int(input("Enter the values:"))
    numbers.append(values)
print(numbers)