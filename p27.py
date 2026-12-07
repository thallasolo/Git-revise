people = int(input("Enter no of people : "))
items  = int(input("Enter no of items: "))

items_recieved = items // people
items_remaining = items % people

print("No of items each person Got:",items_recieved)
print("no of items reamining:",items_remaining)