


### MEthod overriding the child replace a parent method with its own version same name new behaviour 


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating peacefully")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal):
    def eat(self):                        # ← SAME name as parent's eat()
        print(f"{self.name} is eating loudly and fast!")   # ← but DIFFERENT behavior


d = Dog("Whiskey")
d.eat()      # Whiskey is eating loudly and fast!   ← Dog's version wins


class Dog(Animal):
    def bark(self):
        print(f"{self.name} says wooff..")

    def sleep(self):                      # ← override Animal's sleep()
       print(f"{self.name} is sleeping peacefully ")

d = Dog("whiskey")
d.sleep()