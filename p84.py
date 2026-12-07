def sum_even():
    numbers = []
    count = int(input("How many numbers? "))
    for i in range(count):
        n = int(input("Enter number: "))   # ✅ one input, converted to int
        numbers.append(n)
    
    total = 0
    for n in numbers:
        if n % 2 == 0:
            total += n          # ✅ add, don't return yet
    return total                # ✅ return AFTER loop finishes

print(sum_even())