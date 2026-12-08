from z11 import Circle, Rectangle
from z12 import Triangle

def main():
    shapes=[
        Circle(1),
        Rectangle(2, 3),
        Triangle(3, 4, 5),
        Circle(2),
        Rectangle(1, 1),
        Triangle(6, 8, 10),
    ]

    for shape in shapes:
        print(shape.describe())

    by_area=sorted(shapes, key=lambda shape: shape.area())
    print("По возрастанию площади:")
    for shape in by_area:
        print(f"  {shape.name} - {shape.area():.2f}")

    total_area=sum(shape.area() for shape in shapes)
    largest=max(shapes, key=lambda shape: shape.area())
    print(f"Суммарная площадь: {total_area:.2f}")
    print(f"Самая большая фигура: {largest.name} - {largest.area():.2f}")

if __name__=="__main__":
    main()