from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit():
    """
    Test for negative deposit amount
    """
    atm = ATM()
    result = atm.deposit(-1)
    assert result == "Invalid deposit amount"

def test_deposit_zero():
    """
    Test for deposit of zero amount
    """
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0

def test_negative_withdrawal():
    """
    Test for negative withdrawal amount
    """
    atm = ATM()
    result = atm.withdraw(-1)
    assert result == "Invalid withdrawal amount"

def test_withdrawal_exceeds_balance():
    """
    Test for withdrawal exceeding the balance
    """
    atm = ATM(balance=100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_withdrawal_zero():
    """
    Test for withdrawal of zero amount
    """
    atm = ATM()
    result = atm.withdraw(0)
    assert result == 0

def test_check_balance_negative_atm():
    """
    Test for checking balance of an ATM with negative balance
    """
    atm = ATM(balance=-1)
    result = atm.check_balance()
    assert result == -1

def test_check_balance_zero_atm():
    """
    Test for checking balance of an ATM with zero balance
    """
    atm = ATM()
    result = atm.check_balance()
    assert result == 0