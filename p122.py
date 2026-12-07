class Animal:
    def __init__(self,name):

     self.name= name


    def sleep(self):
       print(f"{self.name} is sleeping peacefully")

    def eating(self):
       print(f"{self.name} is eating")

class Dog(Animal):
    def bark(self):
       print(f"{self.name} says woof...")

    def sleep(self):
       super().sleep()
       print(f"{self.name} is snoring loudly")

class cat(Animal):
   def meow(self):
      print(f"{self.name} says meoww...")


my_dog = Dog("Gandu")
my_cat =cat("Tom")

my_dog.sleep()
my_dog.eating()

my_cat.sleep()
my_cat.eating()