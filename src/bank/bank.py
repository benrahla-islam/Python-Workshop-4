import logging

# TODO: Configure the logger to show the date, time, and level.
# Hint: logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        logger.info(f"Account created for {owner} with balance {balance}")

    def deposit(self, amount):
        if amount <= 0:
            logger.error(f"Attempted to deposit negative amount: {amount}")
            raise ValueError("Amount must be positive")
        self.balance += amount
        logger.info(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        # TODO: Implement with logging and exception handling.
        pass
