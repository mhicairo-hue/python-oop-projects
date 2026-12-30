from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

    def perimeter(self):
        return 2 * (self.l + self.w)


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2

    def perimeter(self):
        return 4 * self.s


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return pi * (self.r ** 2)

    def perimeter(self):
        return 2 * pi * self.r


shapes = [Rectangle(5, 4), Square(3), Circle(2)]
for shape in shapes:
    print(shape.area())