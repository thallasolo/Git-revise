def find_max():
    count = int(input("How many numbers? "))
    numbers = []                      # empty list to collect
    for i in range(count):
        n = int(input("Enter number: "))
        numbers.append(n)             # add to list

    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest

print(find_max())

def find_max():
    numbers = []
    count = int(input("How many numbers ?"))
    for i in range(count):
        n = int(input("Enter the numbers: "))
        numbers.append(n)

        biggest = numbers[0]
        for n in numbers:
         if n > biggest:
            biggest = n
    return biggest

print(find_max())

def sum_even():
    numbers = []
    count = int(input("How many numbers ?"))
    for i in range(count):
        n = input(input("Enter the numbers: "))
        numbers.append(n)
    total = 0
    for n in numbers:
        if n % 2 == 0:
         total += n
         return total
    print(sum_even())