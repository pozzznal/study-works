class Item:
    def __init__(self, name, price):
        self.name=name
        self.price=price

    def total(self):
        return self.price


class Service:
    def __init__(self, name, hourly_rate, hours):
        self.name=name
        self.hourly_rate=hourly_rate
        self.hours=hours

    def total(self):
        return self.hourly_rate*self.hours
    
def main():
    positions=[
        Item("Ноутбук", 55000),
        Service("Настройка", 1500, 2),
        Item("Мышь", 1200),
        Service("Аудит", 3000, 1),
        Item("Клавиатура", 900),
    ]

    total=sum(position.total() for position in positions)
    print(f"Суммарная стоимость: {total:.2f} руб")

    most_expensive=max(positions, key=lambda position: position.total())
    print(f"Самая дорогая позиция: {most_expensive.name} - {most_expensive.total():.2f} руб")

    over_thousand=[
        position for position in positions if position.total()>1000
    ]
    names=", ".join(
        f"{position.name} ({position.total():.2f})"
        for position in over_thousand
    )
    print(f"Позиции дороже 1000 руб.: {names}")

    # Проверок isinstance в расчётах нет — работает общий контракт total()

if __name__=="__main__":
    main()