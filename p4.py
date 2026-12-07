##Problem: Ask the user for their age and print their category:

Age = int(input("Please enter your age: "))
if Age <= 0 :
    print("Invalid")
elif Age < 18:
    print("Minor")
elif Age <= 64:
    print("Adult")
elif Age >= 65:
    print("Senior ")
else:
    print("Invalid Age")
