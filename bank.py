class Bank:
    """Manages the bank's accounts."""

    def __init__(self):
        self._accounts = {}

    def add_account(self, account):
        self._accounts[account.account_number] = account

    def find_account(self, account_number):
        return self._accounts.get(account_number)
