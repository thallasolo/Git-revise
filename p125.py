class Shape:
    def info(self):
        print("I am a shape")

class Circle(Shape):
    def area(r):
      return (r * r * 3.14)

class square(Shape):
    def area(s):
        return (s * s)

c = Circle()
s = square()
c.info()
s.info()
c.area(9)