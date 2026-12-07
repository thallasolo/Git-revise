class Animal:
    def __init__(self,name):
        self.name =name

    def eat(self):
        print(f"{self.name} is eating peacefully")

    def sleep(self):
        print(f"{self.name}  is sleeping ")



class Dog(Animal):
        def bark(self):
             print(f"{self.name } says wooff..")

class Cat(Animal):
        def meow(self):
             print(f"{self.name} says meow awwwww")


d = Dog("Whiskey")
c = Cat("Tom")


d.sleep()
c.meow()