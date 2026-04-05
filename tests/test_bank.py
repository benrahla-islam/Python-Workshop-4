import pytest
from bank.bank import BankAccount

def test_deposit():
    """TODO: Test that depositing a positive amount works."""
    acc = BankAccount("Test User", 100)
    acc.deposit(50)
    assert acc.balance == 150

def test_deposit_negative():
    """TODO: Test that depositing a negative amount raises a ValueError."""
    acc = BankAccount("Test User", 100)
    with pytest.raises(ValueError):
        acc.deposit(-50)

def test_withdraw_insufficient_funds():
    """TODO: Write a test case for withdrawing more than the balance."""
    pass
