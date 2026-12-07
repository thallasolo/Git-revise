items = []

n = int(input("How many items? "))

for i in range(n):
    price = int(input(f"Enter price of item {i+1}: "))
    items.append(price)

total = sum(items)

print("Total:", total)

if total >= 50:
    print("You are eligible for Free delivery")
else:
    print(f"Add items worth {50 - total} for free delivery")