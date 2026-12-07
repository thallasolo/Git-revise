class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f" depositing {amount } into Your account please wait")
            print(f" Your total balance is {self.__balance}")
        else:
            print("Error")

    def withdraw(self, amount):
        if amount <= self.__balance:
            print(f"Withdrawing {amount}, please wait...")
            self.__balance -= amount
            print(f"Remaining balance: {self.__balance}")
        else:
            print("Insufficient balance")


acc = BankAccount("Whiskey", 0)
acc.deposit(500)
acc.withdraw(200)
acc.withdraw(1000)

