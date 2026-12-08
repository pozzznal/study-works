from abc import ABC, abstractmethod
import math

class Shape(ABC):
    def __init__(self, name):
        self.name=name

    @abstractmethod
    def area(self):
        """Площадь фигуры - обязательна для наследников"""

    @abstractmethod
    def perimeter(self):
        """Периметр фигуры - обязателен для наследников"""

    def describe(self):
        return (
            f"{self.name}: площадь {self.area():.2f}, "
            f"периметр {self.perimeter():.2f}"
        )

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius=radius

    def area(self):
        return math.pi*self.radius**2

    def perimeter(self):
        return 2*math.pi*self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width=width
        self.height=height

    def area(self):
        return self.width*self.height

    def perimeter(self):
        return 2*(self.width + self.height)

def main():
    shapes=[Circle(1), Rectangle(2, 3)]
    for shape in shapes:
        print(shape.describe())

    try:
        Shape("Фигура")
    except TypeError as error:
        print(f"Перехвачено TypeError: {error}")

    # Ошибка возникает при создании экземпляра, а не при вызове метода

if __name__=="__main__":
    main()