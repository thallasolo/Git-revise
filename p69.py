numbers = []
total_sum = 0
totsl_no = int(input("Emter mo of digits: "))
for i in range(totsl_no):
    values = int(input("Enter the vaklues: "))
    numbers.append(values)
print(numbers)
for n  in numbers:
    total_sum += n
print("the toital sum of numbers in list: ",total_sum)