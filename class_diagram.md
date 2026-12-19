# Class Diagram – Python Banking System

```text
                 +----------------------+
                 |    Account (ABC)     |
                 +----------------------+
                 | account_number       |
                 | holder_name          |
                 | _balance             |
                 | _transactions        |
                 +----------------------+
                 | deposit()            |
                 | withdraw()           |
                 | get_details()        |
                 | show_transactions()  |
                 +----------+-----------+
                            |
              +-------------+-------------+
              |                           |
+---------------------------+  +---------------------------+
|      SavingsAccount       |  |      CurrentAccount       |
+---------------------------+  +---------------------------+
| MINIMUM_BALANCE = 500     |  |                           |
+---------------------------+  +---------------------------+
| withdraw()                |  | withdraw()                |
+---------------------------+  +---------------------------+

+----------------------+       +----------------------+
|        Bank          |       |     Transaction      |
+----------------------+       +----------------------+
| _accounts            |       | transaction_type     |
+----------------------+       | amount               |
| add_account()        |       | balance_after        |
| find_account()       |       +----------------------+
+----------------------+       | __str__()            |
                               +----------------------+
```

## Design explanation
- `Account` is an abstract parent class.
- `SavingsAccount` and `CurrentAccount` inherit from `Account`.
- Each child class has its own `withdraw()` method, demonstrating polymorphism.
- The account balance and transaction list are kept as protected attributes to support encapsulation.
- `Bank` stores and finds account objects.
- `Transaction` stores each transaction's details.
