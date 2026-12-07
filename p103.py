class BankAccount:
    def __init__(self,name,Balance):
        self.name =name
        self.Balance=Balance
    
    def depoist(self,amount):
        self.Balance += amount
        print(f"New Balance: {self.Balance}")
acc1 = BankAccount('rahul',3700)
acc1.depoist(700)