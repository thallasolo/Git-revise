check = []
total_sum = 0
total_numbers = int(input("enter the no of digits: "))

for i in range(total_numbers):
   value = int(input("Enter the number: "))
   check.append(value)


total_sum = sum(check)
print(check)
print(total_sum)