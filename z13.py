from abc import ABC, abstractmethod
import math

class Figure(ABC):
    def __init__(self, name):
        self.name=name

    @property
    @abstractmethod
    def area(self):
        """Площадь как свойство: читается без скобок"""

    def describe(self):
        return f"{self.name}: площадь {self.area:.2f}"

class RectangleFigure(Figure):
    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width=width
        self.height=height

    @property
    def area(self):
        return self.width*self.height


class CircleFigure(Figure):
    def __init__(self, radius):
        super().__init__("Круг")
        self.radius=radius

    @property
    def area(self):
        return math.pi*self.radius**2

def main():
    figures=[RectangleFigure(2, 3), CircleFigure(1)]
    for figure in figures:
        print(figure.describe())
        print("  area без скобок =", f"{figure.area:.2f}")

    try:
        Figure("Фигура")
    except TypeError as error:
        print(f"Перехвачено TypeError: {error}")

if __name__=="__main__":
    main()