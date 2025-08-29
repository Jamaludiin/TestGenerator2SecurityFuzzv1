from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit_type_safety():
    """
    Test that deposit method raises an error for non-numeric input
    """
    atm = ATM()
    assert atm.deposit("abc") == "Invalid deposit amount"

def test_negative_withdraw_type_safety():
    """
    Test that withdraw method raises an error for non-numeric input
    """
    atm = ATM()
    assert atm.withdraw("abc") == "Invalid withdrawal amount"

def test_negative_deposit_overflow():
    """
    Test that deposit method raises an error for overflow
    """
    atm = ATM(2147483647)
    assert atm.deposit(1) == "Invalid deposit amount"

def test_negative_withdraw_overflow():
    """
    Test that withdraw method raises an error for overflow
    """
    atm = ATM(0)
    assert atm.withdraw(2147483647) == 0

def test_negative_insufficient_funds():
    """
    Test that withdraw method raises an error for insufficient funds
    """
    atm = ATM(0)
    assert atm.withdraw(1) == "Insufficient funds"

def test_negative_balance_boundary():
    """
    Test that deposit method works correctly at balance boundary
    """
    atm = ATM(0)
    assert atm.deposit(0) == 0

def test_negative_check_balance_type_safety():
    """
    Test that check_balance method returns the correct value
    """
    atm = ATM()
    assert atm.check_balance() == atm.balance