class Atm:
    def __init__(self,balance):
        self._balance = balance

    def verify_pin(self,pin):
        print("Verifing pin please wait for a moment")

        if pin == 1234:
            return True
        else:
            return False



    def check_balance(self,pin):
        if self.verify_pin(pin):
            print(f"Your bank balance is {self._balance} rupees")

    def withdraw(self,pin,amount):
        if self.verify_pin(pin):
            if amount <= self._balance:
                self._balance -= amount
                print(f"the remaining amount left {self._balance}")
            else:
              print("insufficient balance")
 
atm =Atm(78900)
atm.verify_pin(1234)
atm.check_balance(1234)
atm.withdraw(1234,565600)
    