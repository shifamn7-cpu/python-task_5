#5)SHAPE DRAWING APPLICATION
from abc import ABC,abstractmethod
import math
class shape(ABC):
    @abstractmethod
    def area (self):
        pass
    @abstractmethod
    def draw (self):
        pass
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return math.pi*self.radius*self.radius
    def draw(self):
        print("Drawing Circle")
class rectangle(shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def draw(self):
        print("Drawing Rectangle")
class Triangle(shape):
    def __init__(self,height,base):
        self.height=height
        self.base=base
    def area(self):
        return 0.5*self.height*self.base
    def draw(self):
        print("Drawing Triangle")
shapes=[circle(5),rectangle(4,6),Triangle(3,8)]
for shape in shapes:
    shape.draw()
    print("Area:",shape.area())
    print("-----")