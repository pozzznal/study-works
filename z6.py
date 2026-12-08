class Vector2D:
    def __init__(self, x, y):
        self.x=x
        self.y=y

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x+other.x, self.y+other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x-other.x, self.y-other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x*scalar, self.y*scalar)

    def __neg__(self):
        return Vector2D(-self.x, -self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y)==(other.x, other.y)

    def __abs__(self):
        return (self.x**2+self.y**2)**0.5

    def __str__(self):
        return f"Vector2D({self.x}, {self.y})"

def main():
    v1=Vector2D(1, 2)
    v2=Vector2D(3, -1)
    print("v1 + v2 =", v1 + v2)
    print("v1 - v2 =", v1 - v2)
    print("v1 == Vector2D(1, 2):", v1==Vector2D(1, 2))
    print("abs(v2) =", abs(v2))
    print("v1 =", v1)

if __name__=="__main__":
    main()