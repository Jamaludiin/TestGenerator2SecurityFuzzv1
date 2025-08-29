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

def test_insufficient_funds():
    atm = ATM(100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_valid_deposit():
    atm = ATM()
    result = atm.deposit(10)
    assert result == "Deposit successful"

def test_valid_withdrawal():
    atm = ATM(100)
    result = atm.withdraw(50)
    assert result == "Withdrawal successful"