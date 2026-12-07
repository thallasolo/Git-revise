class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.set_year(year)

    def start(self):              # ← must be at same indent as __init__
        print(f"{self.brand} {self.model} is starting...")

    def info(self):
        print(f"----- Car Info -----\nBrand : {self.brand}\nModel : {self.model}\nYear  : {self.get_year()}\n--------------------")

    def get_year(self):
        return self.__year

    def set_year(self, new_year):
        if new_year > 1885:
            self.__year = new_year
        else:
            print("Invalid year!")
            self.__year = 1886


car1 = Car("Hyundai", "Sedan", -500
           )     
car1.start()
car1.info()  

car2 = Car("Maruit","alto 800",2005)
car2.start()
car2.info()