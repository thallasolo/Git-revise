class ATM:
    def check_pin(self, pin):
        print("Verifying PIN...")
        if pin == 1234:
            return True
        else:
            return False

    def __dispensing(self, amount):
        print(f"Dispensing {amount}")

    def withdraw(self, pin, amount):
        if self.check_pin(pin):
            self.__dispensing(amount)
            print("Take your cash")
        else:
            print("Invalid password")


atm1 = ATM()
atm1.withdraw(1230, 9000)