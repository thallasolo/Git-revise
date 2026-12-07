class Dog:
    def __init__(self,name):
        self.name =name

    def sound(self):
     print(f"{self.name} says woof..")

class Cat:
    def __init__(self,name):
             self.name =name

    def sound(self):
         print(f"{self.name} says meow..")

my_dog = Dog("Rocky")
my_cat = Cat("tom")

for pets in [my_dog,my_cat]:
    pets.sound()
    