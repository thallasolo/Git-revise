class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"Starting the {self.brand}")


class Car(Vehicle):
    def __init__(self, brand, wheels):
        super().__init__(brand)        # Vehicle saves brand
        self.wheels = wheels           # Car saves wheels


class ElectricCar(Car):                # ← inherits from CAR, not Vehicle
    def __init__(self, brand, battery):
        super().__init__(brand, 4)     # Car saves brand + 4 wheels
        self.battery = battery         # ElectricCar saves battery

    def charge(self):
        print(f"{self.brand} is charging, please wait...")


V = ElectricCar("Tesla", "80 percentage")

V.start()
V.charge()