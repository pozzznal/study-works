class Cat:
    def speak(self):
        return "мяу"

class Robot:
    def speak(self):
        return "зипзипзопзоп"

class Human:
    def speak(self):
        return "бембелем бембелем"

def main():
    crowd=[Cat(), Robot(), Human()]
    for member in crowd:
        print(member.speak())

    # Строка не имеет метода speak(): duck typing проверяет поведение,
    # а не тип, поэтому ошибка обнаруживается только при вызове

    crowd.append("прост строка")
    print("Добавили в список строку - у неё нет метода speak():")
    try:
        for member in crowd:
            print(member.speak())
    except AttributeError as error:
        print(f"Перехвачено AttributeError: {error}")

    # Отсутствие метода обнаруживается при вызове, а не при создании списка

if __name__=="__main__":
    main()