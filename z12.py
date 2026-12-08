import math
from z11 import Circle, Rectangle, Shape

class Triangle(Shape):
    def __init__(self, a, b, c):
        if min(a, b, c)<=0:
            raise ValueError("Стороны треугольника должны быть положительными")
        if a+b<=c or a+c<=b or b+c<=a:
            raise ValueError("Нарушено неравенство треугольника")
        super().__init__("Треугольник")
        self.a=a
        self.b=b
        self.c=c

    def area(self):
        semiperimeter=(self.a+self.b+self.c)/2
        return math.sqrt(
            semiperimeter
            *(semiperimeter-self.a)
            *(semiperimeter-self.b)
            *(semiperimeter-self.c)
        )

    def perimeter(self):
        return self.a+self.b+self.c

class BrokenShape(Shape):
    def area(self):
        return 0.0

def main():
    shapes=[Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    for shape in shapes:
        print(shape.describe())

    try:
        BrokenShape("Обломок")
    except TypeError as error:
        print(f"Перехвачено TypeError: {error}")

if __name__=="__main__":
    main()