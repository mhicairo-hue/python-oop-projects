from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCard(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount} EGP using Credit Card")


class Cash(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount} EGP using Cash")


class MobileWallet(Payment):
    def process_payment(self, amount):
        print(f"Processing {amount} EGP using Mobile Wallet")


def make_payment(payment_method, amount):
    payment_method.process_payment(amount)


# Create one object from each class (Requirement 4)
credit = CreditCard()
cash = Cash()
wallet = MobileWallet()

# Process three different payments using the bonus function (Requirements 5 & 6)
make_payment(credit, 500)
make_payment(cash, 200)
make_payment(wallet, 300)