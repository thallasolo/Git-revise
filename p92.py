def find_max():
    numbers = []
    count = int(input("enter how many numbers: "))
    for i in range(count):
        n = int(input("enter the numbers: "))
        numbers.append(n)

    max = numbers[0]
    for n in numbers:
        if n > max:
          max = n
    return max


print(find_max())