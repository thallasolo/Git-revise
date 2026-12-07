class Bankaccount:
    def __init__(self,name,balance):
        self.__balance = balance
        self.name =name
    def get_balance(self):
        print(f"Balance: {self.__balance}")

    def depoist(self,amount):
        if amount < 0:
            print("Invalid amount")
        else:
            self.__balance += amount

acc1 =Bankaccount('solomon',3000)
acc1.get_balance()
acc1.depoist(900)
acc1.get_balance()