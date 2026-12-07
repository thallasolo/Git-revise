while True:
    print("\n Simple Calculator \n" \
    "Select an option: \n" \
    "1.Add \n" \
    "2.Sub \n" \
    "3.Mul \n" \
    "4.Div \n"
    "5.Exit \n")

    option = int(input("Enter Your Choice: "))
    if option == 5:
       print("Exiting.....")
       break
    else:
     a = int(input("Enter a number: "))
     b = int(input("Enter a number: "))

    if option == 1:
     print("result: ",a+b)
    elif option == 2:
       print("result: ",a-b)
    elif option == 3:
       print("result: ",a*b)
    elif option == 4:
       if b != 0:
          print("result: ",a/b)
       else:
          print("Invalid number")

        