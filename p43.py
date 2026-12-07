def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return None
    return a / b

def mod(a, b):
    if b == 0:
        return None
    return a % b

def floor_div(a, b):
    if b == 0:
        return None
    return a // b

def power(a, b):
    return a ** b

def get_numbers():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            return num1, num2
        except ValueError:
            print("Invalid number, please try again.")

def show_history(history):
    if not history:
        print("No calculations yet.")
        return
    print("\n=== Calculation History ===")
    for i, entry in enumerate(history):
        print(i, "->", entry)
    print("===========================\n")

def unit_converter():
    while True:
        print("\n=== Unit Converter ===")
        print("1. km -> miles")
        print("2. miles -> km")
        print("3. Celsius -> Fahrenheit")
        print("4. Fahrenheit -> Celsius")
        print("5. kg -> pounds")
        print("6. pounds -> kg")
        print("0. Back to main menu")
        choice = input("Enter your choice: ")

        if choice == "0":
            break

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Invalid number.")
            continue

        if choice == "1":
            result = value * 0.621371
            print(f"{value} km = {result} miles")
        elif choice == "2":
            result = value / 0.621371
            print(f"{value} miles = {result} km")
        elif choice == "3":
            result = value * 9/5 + 32
            print(f"{value} °C = {result} °F")
        elif choice == "4":
            result = (value - 32) * 5/9
            print(f"{value} °F = {result} °C")
        elif choice == "5":
            result = value * 2.20462
            print(f"{value} kg = {result} pounds")
        elif choice == "6":
            result = value / 2.20462
            print(f"{value} pounds = {result} kg")
        else:
            print("Invalid option.")

def main():
    history = []

    while True:
        print("\n=== Simple Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")
        print("6. Floor Division")
        print("7. Power")
        print("8. Unit Converter")
        print("9. Show History")
        print("0. Exit")

        option = input("Enter your choice: ")

        if option == "0":
            print("Exiting....")
            break

        if option == "8":
            unit_converter()
            continue

        if option == "9":
            show_history(history)
            continue

        if option in {"1", "2", "3", "4", "5", "6", "7"}:
            num1, num2 = get_numbers()
            result = None
            op_symbol = ""

            if option == "1":
                result = add(num1, num2)
                op_symbol = "+"
            elif option == "2":
                result = sub(num1, num2)
                op_symbol = "-"
            elif option == "3":
                result = mul(num1, num2)
                op_symbol = "*"
            elif option == "4":
                result = div(num1, num2)
                op_symbol = "/"
            elif option == "5":
                result = mod(num1, num2)
                op_symbol = "%"
            elif option == "6":
                result = floor_div(num1, num2)
                op_symbol = "//"
            elif option == "7":
                result = power(num1, num2)
                op_symbol = "**"

            if result is None:
                print("Invalid operation (likely division by zero).")
            else:
                print(f"Result: {result}")
                entry = f"{num1} {op_symbol} {num2} = {result}"
                history.append(entry)
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()