class shape:
    def __init__(self):
        self.area = 0
    
class Rectangle:
    def __init__(self,lenght, width):
        self.length = lenght
        self.width = width

    def area(self):
        return self.length *  self.width


recta = Rectangle(10,20)

print(recta.area())