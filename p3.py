# Asking user marks and give them grades

Marks  = int(input("Enter Your Marks: "))
if Marks > 100 or Marks < 0:
    print("Invalid Number")
elif Marks >= 90:
    print("Grade A")
elif 89 >= Marks >= 75:
    print("Grade B")
elif 74 >= Marks >= 50:
    print("Grade c")
else:
    print("Failed")