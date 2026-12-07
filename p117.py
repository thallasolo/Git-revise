class Triangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return 0.5 * self.length * self.breadth


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


tri = Triangle(6, 9)
s = Square(8)

for shape in [tri, s]:
    print(shape.area())