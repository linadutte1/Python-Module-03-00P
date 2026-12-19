# Module 03 – Object-Oriented Python

## Project: Python Banking System

This console-based project demonstrates object-oriented programming in Python.

## Features
- Create savings and current accounts
- Deposit money
- Withdraw money
- Display account details and balance
- View transaction history
- Validate invalid amounts and insufficient balance

## OOP concepts used
1. **Class and Object:** `Account`, `Bank`, `Transaction`, and their objects.
2. **Constructor:** `__init__()` initializes objects.
3. **Encapsulation:** Account balance and transaction records are stored in protected attributes.
4. **Inheritance:** `SavingsAccount` and `CurrentAccount` inherit from `Account`.
5. **Polymorphism:** Both account types implement their own `withdraw()` method.
6. **Abstraction:** `Account` is an abstract class with an abstract `withdraw()` method.

## Project files
- `main.py` – menu-driven application
- `accounts.py` – account classes and OOP concepts
- `bank.py` – account management
- `transaction.py` – transaction record class
- `class_diagram.md` – class diagram and design explanation

## Requirements
- Python 3.8 or later
- No external libraries required

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

## Example workflow
1. Choose 1 to create a savings account.
2. Enter the account holder name and opening balance (at least Rs. 500 for withdrawals to remain valid).
3. Use the displayed account number for deposits, withdrawals, and viewing details.
4. Choose 7 to exit.

## Note
This is an educational demonstration project. It does not connect to a real bank or process real money.
