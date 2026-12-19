from abc import ABC, abstractmethod
from transaction import Transaction


class Account(ABC):
    """Abstract base class for all bank accounts."""

    _next_account_number = 1001

    def __init__(self, holder_name, opening_balance=0):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self.account_number = str(Account._next_account_number)
        Account._next_account_number += 1

        self.holder_name = holder_name
        self._balance = float(opening_balance)  # Encapsulated balance
        self._transactions = []

        if opening_balance > 0:
            self._transactions.append(
                Transaction("Opening balance", opening_balance, self._balance)
            )

    @property
    def balance(self):
        """Read-only access to the account balance."""
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self._balance += amount
        self._transactions.append(Transaction("Deposit", amount, self._balance))

    @abstractmethod
    def withdraw(self, amount):
        """Each account type provides its own withdrawal rule."""
        pass

    def _record_withdrawal(self, amount):
        self._balance -= amount
        self._transactions.append(Transaction("Withdrawal", amount, self._balance))

    def get_details(self):
        return (
            f"\nAccount Type: {self.__class__.__name__}"
            f"\nAccount Number: {self.account_number}"
            f"\nHolder Name: {self.holder_name}"
            f"\nBalance: Rs. {self.balance:.2f}"
        )

    def show_transactions(self):
        print("\n--- Transaction History ---")
        if not self._transactions:
            print("No transactions yet.")
            return
        for item in self._transactions:
            print(item)


class SavingsAccount(Account):
    """Savings account keeps a minimum balance of Rs. 500."""

    MINIMUM_BALANCE = 500

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.balance - amount < self.MINIMUM_BALANCE:
            raise ValueError("Insufficient balance. Rs. 500 minimum must remain.")
        self._record_withdrawal(amount)


class CurrentAccount(Account):
    """Current account allows withdrawal up to the available balance."""

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self._record_withdrawal(amount)
