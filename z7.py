from z6 import Vector2D

def main():
    v=Vector2D(2, -3)
    print("v * 3 =", v * 3)
    print("-v =", -v)
    try:
        print(v * "текст")
    except TypeError as error:
        print(f"Перехвачено TypeError: {error}")

    # __mul__ вернул NotImplemented: Python не нашёл подходящую отражённую
    # операцию и поднял TypeError. Оба метода создают новый объект

if __name__=="__main__":
    main()