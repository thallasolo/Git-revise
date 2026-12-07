class dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def bark(self):
        print(f"{self.name} say woof!!!")


dog1 = dog("spany",4)
dog1.bark()