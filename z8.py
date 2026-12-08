class Money:
    def __init__(self, amount, currency="руб."):
        if amount<0:
            raise ValueError("Сумма не может быть отрицательной")
        self.amount=round(float(amount), 2)
        self.currency=currency

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency)==(other.amount, other.currency)

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency!=other.currency:
            raise ValueError("Сравнивать можно только одинаковые валюты")
        return self.amount<other.amount

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency!=other.currency:
            raise ValueError("Складывать можно только одинаковые валюты")
        return Money(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

def main():
    wallet=[Money(150), Money(50), Money(300), Money(100)]
    for money in sorted(wallet):
        print(money)

    total=wallet[0]
    for money in wallet[1:]:
        total=total + money
    print("Итого:", total)

    try:
        Money(100)<Money(100, "USD")
    except ValueError as error:
        print(f"Перехвачено ValueError: {error}")

    wallet_map={Money(100): "стипендия"}
    print("Money как ключ словаря:", wallet_map[Money(100)])

    # __hash__ согласован с __eq__, поэтому ключ найден

if __name__=="__main__":
    main()