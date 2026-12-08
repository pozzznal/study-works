class Bird:
    def __init__(self, name):
        self.name=name

    def move(self):
        return "Перемещается"

class Sparrow(Bird):
    def move(self):
        return "Летит"

class Penguin(Bird):
    def move(self):
        return "Плавает"

def main():
    birds=[Sparrow("Воробей"), Penguin("Пингвин"), Bird("Птица")]
    for bird in birds:
        print(f"{bird.name}: {bird.move()}")
    print("isinstance(воробей, Bird):", isinstance(birds[0], Bird))
    print("isinstance(пингвин, Bird):", isinstance(birds[1], Bird))

    # Полиморфизм подтипов опирается на общий базовый класс и переопределение,
    # утиная типизация — только на совпадение имён методов

if __name__=="__main__":
    main()