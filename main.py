from bank import Bank
from accounts import SavingsAccount, CurrentAccount


def main():
    bank = Bank()

    while True:
        print("\n===== PYTHON BANKING SYSTEM =====")
        print("1. Create Savings Account")
        print("2. Create Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Show Account Details")
        print("6. Show Transaction History")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice in ("1", "2"):
            name = input("Enter account holder name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            try:
                opening_balance = float(input("Enter opening balance: "))
                if choice == "1":
                    account = SavingsAccount(name, opening_balance)
                else:
                    account = CurrentAccount(name, opening_balance)
                bank.add_account(account)
                print(f"Account created successfully. Account number: {account.account_number}")
            except ValueError as error:
                print(f"Invalid amount: {error}")

        elif choice in ("3", "4", "5", "6"):
            account_number = input("Enter account number: ").strip()
            account = bank.find_account(account_number)
            if account is None:
                print("Account not found.")
                continue

            if choice == "3":
                try:
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                    print("Deposit successful.")
                except ValueError as error:
                    print(f"Error: {error}")
            elif choice == "4":
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                    print("Withdrawal successful.")
                except ValueError as error:
                    print(f"Error: {error}")
            elif choice == "5":
                print(account.get_details())
            else:
                account.show_transactions()

        elif choice == "7":
            print("Thank you for using the banking system.")
            break
        else:
            print("Please enter a valid choice.")


if __name__ == "__main__":
    main()
