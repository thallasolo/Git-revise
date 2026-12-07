# Example 2
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} is starting")

class ElectricCar(Vehicle):          # child
    def __init__(self, brand, battery):
        super().__init__(brand)      # reuse parent's setup
        self.battery = battery       # add new attribute

    def charge(self):
        print(f"{self.brand} is charging — battery: {self.battery}%")

car = ElectricCar("Tesla", 80)
car.start()    # inherited ✅
car.charge()   # its own ✅