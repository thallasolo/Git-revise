grocery = {
    "rice": 2,
    "milk": 1,
    "eggs": 12,
    "bread": 1,
    "apples": 5
}

# 1. Print each item and quantity
for item in grocery:
    print(item, grocery[item])

# 2 & 3. Check an item's quantity
item = input("Enter item to check: ")
print(grocery.get(item, "Item not found"))

# 4 & 5. Add or update an item
new_item = input("Enter item to add/update: ")
quantity = int(input("Enter quantity: "))

if new_item in grocery:
    grocery[new_item] += quantity
else:
    grocery[new_item] = quantity

print(grocery)

# 6. Items with quantity 5 or more
big_items = {}

for item in grocery:
    if grocery[item] >= 5:
        big_items[item] = grocery[item]

print(big_items)

# 7. Item with highest quantity
max_item = None
max_quantity = 0

for item in grocery:
    if grocery[item] > max_quantity:
        max_quantity = grocery[item]
        max_item = item

print(max_item, max_quantity)