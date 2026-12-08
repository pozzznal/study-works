class Duration:
    def __init__(self, minutes, seconds):
        if minutes<0 or seconds<0:
            raise ValueError("Длительность не может быть отрицательной")
        self.total_seconds=minutes*60+seconds
        self.minutes=self.total_seconds//60
        self.seconds=self.total_seconds%60

    def __add__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return Duration(0, self.total_seconds+other.total_seconds)

    def __sub__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        difference=self.total_seconds-other.total_seconds
        if difference<0:
            raise ValueError("Результат вычитания не может быть отрицательным")
        return Duration(0, difference)

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self.total_seconds==other.total_seconds

    def __lt__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self.total_seconds<other.total_seconds

    def __str__(self):
        return f"{self.minutes}:{self.seconds:02d}"

def main():
    first=Duration(2, 50)
    second=Duration(1, 20)
    print(f"{first} + {second} = {first + second}")

    try:
        Duration(1, 0) - Duration(2, 0)
    except ValueError as error:
        print(f"Перехвачено ValueError: {error}")

    durations=[Duration(3, 45), Duration(1, 20), Duration(4, 10), Duration(2, 50)]
    print("Отсортировано без key:", ", ".join(str(item) for item in sorted(durations)))

    # Семантика интуитивна: сложение и вычитание времени работают как
    # привычная арифметика, а секунды автоматически переносятся в минуты

if __name__=="__main__":
    main()