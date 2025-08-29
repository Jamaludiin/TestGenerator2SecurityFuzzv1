from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_security_deposit_positive():
    atm = ATM()
    result = atm.deposit(100)
    assert result == 100
    assert atm.balance == 100

def test_security_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0
    assert atm.balance == 0

def test_security_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"
    assert atm.balance == 0

def test_security_withdraw_positive():
    atm = ATM(100)
    result = atm.withdraw(50)
    assert result == 50
    assert atm.balance == 50

def test_security_withdraw_zero():
    atm = ATM(100)
    result = atm.withdraw(0)
    assert result == 100
    assert atm.balance == 100

def test_security_withdraw_negative():
    atm = ATM(100)
    result = atm.withdraw(-50)
    assert result == "Invalid withdrawal amount"
    assert atm.balance == 100

def test_security_withdraw_insufficient():
    atm = ATM(100)
    result = atm.withdraw(150)
    assert result == "Insufficient funds"
    assert atm.balance == 100

def test_security_check_balance():
    atm = ATM(100)
    result = atm.check_balance()
    assert result == 100
    assert atm.balance == 100