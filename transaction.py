class Transaction:
    """Stores details of one account transaction."""

    def __init__(self, transaction_type, amount, balance_after):
        self.transaction_type = transaction_type
        self.amount = float(amount)
        self.balance_after = float(balance_after)

    def __str__(self):
        return (
            f"{self.transaction_type}: Rs. {self.amount:.2f} "
            f"| Balance: Rs. {self.balance_after:.2f}"
        )
