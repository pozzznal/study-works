from z8 import Money

def main():
    wallet=[
        Money(150),
        Money(100, "USD"),
        Money(300),
        Money(50, "USD"),
        Money(100),
        Money(200, "USD"),
    ]

    rubles=[money for money in wallet if money.currency=="руб."]
    print("Суммы в рублях:", ", ".join(str(money) for money in rubles))

    total=rubles[0]
    for money in rubles[1:]:
        total=total+money
    print("Итого в рублях:", total)

    print(
        "Рубли по возрастанию:",
        ", ".join(str(money) for money in sorted(rubles)),
    )
    dollars=[money for money in wallet if money.currency == "USD"]
    print(
        "Доллары по возрастанию:",
        ", ".join(str(money) for money in sorted(dollars)),
    )

    position=wallet.index(Money(300))
    print(f"index(Money(300)) = {position}: сработал перегруженный __eq__")

if __name__=="__main__":
    main()