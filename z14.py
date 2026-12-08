from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, account):
        self.account=account
        self.paid_total=0.0

    @abstractmethod
    def pay(self, amount):
        """Проводит оплату на сумму amount"""

    @abstractmethod
    def refund(self, amount):
        """Возвращает сумму amount"""

    def info(self):
        return (
            f"{type(self).__name__} ({self.account}): "
            f"оплачено {self.paid_total:.2f} руб."
        )

class CardPayment(Payment):
    def __init__(self, account, balance=5000.0):
        super().__init__(account)
        self.balance=float(balance)

    def pay(self, amount):
        if amount>self.balance:
            raise ValueError("Недостаточно средств на карте")
        self.balance-=amount
        self.paid_total+=amount

    def refund(self, amount):
        if amount>self.paid_total:
            raise ValueError("Возврат превышает сумму оплаты")
        self.balance+=amount
        self.paid_total-=amount


class CryptoPayment(Payment):
    def __init__(self, account, rate=90.0, balance=100.0):
        super().__init__(account)
        self.rate=rate
        self.balance=balance

    def pay(self, amount):
        coins=amount/self.rate
        if coins>self.balance:
            raise ValueError("Недостаточно криптовалюты")
        self.balance-=coins
        self.paid_total+=amount

    def refund(self, amount):
        if amount>self.paid_total:
            raise ValueError("Возврат превышает сумму оплаты")
        self.balance+=amount/self.rate
        self.paid_total-=amount


def process(payments, amount):
    for payment in payments:
        payment.pay(amount)
        print(payment.info())

def main():
    payments=[
        CardPayment("Абубакароу", balance=5000),
        CryptoPayment("Кокин", rate=90.0, balance=100.0),
    ]
    process(payments, 1000)

    print("isinstance(CardPayment, Payment):", isinstance(payments[0], Payment))
    try:
        Payment("Просвирня")
    except TypeError as error:
        print(f"Перехвачено TypeError: {error}")

if __name__=="__main__":
    main()