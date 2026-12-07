"""A small bank-account class demonstrating encapsulation and validation."""


class Account:
    """Represent a simple account with a non-negative balance."""

    def __init__(self, opening_balance=0):
        """Create an account and validate its opening balance."""
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._balance = opening_balance

    @property
    def balance(self):
        """Return the current balance without allowing direct assignment."""
        return self._balance

    def deposit(self, amount):
        """Add a positive amount to the account."""
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        """Remove a positive amount if sufficient funds are available."""
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount


def main():
    """Demonstrate deposits, withdrawals and the balance property."""
    account = Account()
    print("Starting balance:", account.balance)
    account.deposit(100)
    account.withdraw(75)
    print("Ending balance:", account.balance)


if __name__ == "__main__":
    main()
