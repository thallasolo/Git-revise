class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def bark(self):
        print(f"{self.name} says woof!, and i am {self.age} years old")

dog1 = Dog("Dharampal",3)
dog2 = Dog("chimtu",4)
dog3 = Dog("ganja",6)
dog1.bark()
dog2.bark()


dog3.bark()