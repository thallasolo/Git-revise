numbers = []
count = int(input("Enter count: "))
for i in range(count):
    insert = int(input("Enter the numbers: "))
    numbers.append(insert)

    biggest = numbers[0]
    second = 0
    for n in numbers:
        if n > biggest:
            biggest = n

print(biggest)

print(numbers)