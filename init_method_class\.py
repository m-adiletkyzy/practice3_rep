class shape:
    def __init__(self):
        self.area = 0
class Square:
    def __init__(self, leng):
        self.length = leng
    def area(self):
        return self.length ** 2

Shape = shape()
print(Shape.area)

square = Square(30)
print(square.area())