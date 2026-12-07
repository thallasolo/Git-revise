class rectangle:
    def area(self):
     return 6 * 4

class circle:
    def area(self):
     return 3.14 * 5*5

for shapes in [rectangle(),circle()]:
    print(shapes.area())

class   dog:
   def sound(self):
      return "woof .."
class cat:
   def sound(self):
      return "meow"

for pets in [dog(),cat()]:
   print(pets.sound())