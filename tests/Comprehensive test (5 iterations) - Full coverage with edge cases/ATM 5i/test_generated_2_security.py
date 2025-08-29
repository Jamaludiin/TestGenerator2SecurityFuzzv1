from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_positive():
    atm = ATM()
    result = atm.deposit(100)
    assert result == 100

def test_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0

def test_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_deposit_large_amount():
    atm = ATM()
    result = atm.deposit(1e10)
    assert result == "Invalid deposit amount"

def test_withdraw_positive():
    atm = ATM(100)
    result = atm.withdraw(50)
    assert result == 50

def test_withdraw_zero():
    atm = ATM(100)
    result = atm.withdraw(0)
    assert result == 100

def test_withdraw_negative():
    atm = ATM(100)
    result = atm.withdraw(-50)
    assert result == "Invalid withdrawal amount"

def test_withdraw_insufficient_funds():
    atm = ATM(100)
    result = atm.withdraw(150)
    assert result == "Insufficient funds"

def test_check_balance():
    atm = ATM(100)
    result = atm.check_balance()
    assert result == 100