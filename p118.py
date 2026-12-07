class circle:
    def area(self,radius):
        return 3.14 * radius*radius

class rectangle:
    def area(self,length,height):
        return 2 *length*height


c = circle()
r = rectangle()
for shapes in [c,r]:
    print(c.area(8),r.area(7,10))