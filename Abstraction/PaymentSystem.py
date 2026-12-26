from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CashPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using cash.")


class CardPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using card.")


cash = CashPayment()
card = CardPayment()

cash.pay(1000)
card.pay(2000)