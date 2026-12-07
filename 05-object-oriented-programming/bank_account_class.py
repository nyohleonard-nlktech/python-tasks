"""A small bank-account class demonstrating encapsulation and properties."""


class Account:
    def __init__(self):
        self._balance = 0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount


def main():
    account = Account()
    print("Starting balance:", account.balance)
    account.deposit(100)
    account.withdraw(75)
    print("Ending balance:", account.balance)


if __name__ == "__main__":
    main()
