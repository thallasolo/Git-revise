class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
        def sleep(self):
             print("Sleeping")


class Puppy(Dog):
        def play(self):
              print("playing")


p= Puppy()
p.eat()
p.sleep()
p.play()