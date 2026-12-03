"""
Objects of a superclass should be replaceable with objects of its subclasses without breaking 
the expected behaviour.

Scenario: Banking System - You're building a banking application.

You create a base class BankAccount with these methods:
- deposit(amount)
- withdraw(amount)
- get_balance()

You then create two account types:
1. SavingsAccount
2. FixedDepositAccount

Both inherit from BankAccount.
"""


class BankAccount:
    def deposit(self, amount):
        pass

    def withdraw(self, amount):
        pass

    def get_balance(self):
        pass


class SavingsAccount(BankAccount):
    pass

class FixedDepositAccount(BankAccount):
    pass


"""
Requirement change
The bank decides that:
- Savings accounts support deposits and withdrawals.
- Fixed deposits support deposits.
- Fixed deposits do not allow withdrawals until maturity.

Your current inheritance structure promises that every BankAccount supports withdraw().

Your challenge: How would you implement this new requirement?
"""

"""
My answer
------------------------------

ohhh right thats it, 
take the common ones to parent class or do not put in parent class what the child cannot satisfy!
"""

class BankAccount:
    def desposit(self, amount):
        pass

    def get_balance(self):
        pass

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        pass

class FixedDepositAccount(BankAccount):
    pass

"""
Now:
- Both subclasses honour the parent's contract.
- Savings accounts add withdrawal capability.
- Fixed deposits aren't forced to support withdrawals.
- Code expecting a BankAccount can safely work with either.
"""
