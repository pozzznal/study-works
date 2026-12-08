from z1 import Cat, Robot, Human

class Car:
    def speak(self):
        return "брбрбрбрбррббрвп"

def speak_all(participants):
    for participant in participants:
        print(participant.speak())

def main():
    participants=[Cat(), Robot(), Human(), Car()]
    speak_all(participants)

    # Функция speak_all() не изменялась при добавлении Car

if __name__=="__main__":
    main()