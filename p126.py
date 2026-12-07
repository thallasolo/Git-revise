class Animal:
    def __init__(self,name):
        self.name =name

    def sound(self):
        print(f"{self.name } is making sounds. kuuu")

class Brid(Animal):
    def __init__(self, name,color):

        super().__init__(name)
        self.color =color
    def fly(self):
        print(f"That {self.color} color {self.name } is flying")


b = Brid("apex","black")

b.sound()
b.fly()

