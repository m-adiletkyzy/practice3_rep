import math
class Point:
    def __init__(self,xc,yc):
        self.x = xc
        self.y = yc
    def show(self):
        print(f"x={self.x} y={self.y}")
    def move(self, nx, ny):
        self.x = nx
        self.y = ny
    def dist(self, ox,oy):
        ans  = math.sqrt((ox - self.x)**2 + (oy - self.y)**2)
        return ans
    

p1 = Point(2, 3)

p1.show()
p1.move(4, 6)
p1.show()

print(f"distance : {p1.dist(8, 9)}")