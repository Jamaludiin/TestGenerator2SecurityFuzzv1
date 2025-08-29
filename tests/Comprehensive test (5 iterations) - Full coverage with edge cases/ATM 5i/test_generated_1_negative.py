from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit():
    atm = ATM()
    result = atm.deposit(-10)
    assert result == "Invalid deposit amount"

def test_negative_withdrawal():
    atm = ATM()
    result = atm.withdraw(-10)
    assert result == "Invalid withdrawal amount"

def test_insufficient_funds_withdrawal():
    atm = ATM(balance=100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_non_numeric_deposit():
    atm = ATM()
    result = atm.deposit("abc")
    assert result == "Invalid deposit amount"

def test_non_numeric_withdrawal():
    atm = ATM()
    result = atm.withdraw("abc")
    assert result == "Invalid withdrawal amount"

def test_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0

def test_withdrawal_zero():
    atm = ATM(balance=100)
    result = atm.withdraw(0)
    assert result == 100

def test_check_balance_negative():
    atm = ATM()
    result = atm.check_balance()
    assert result == 0