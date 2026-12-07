# Example 1
class Animal:                        # parent
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

class Dog(Animal):                   # child — inherits everything from Animal
    def bark(self):                  # adds its own method
        print(f"{self.name} says Woof!")

d = Dog("Buddy")
d.eat()    # ✅ inherited from Animal
d.bark()   # ✅ its own method