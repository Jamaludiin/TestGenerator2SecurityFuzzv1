from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_positive():
    atm = ATM()
    result = atm.deposit(100)
    assert result == 100

def test_withdraw_positive():
    atm = ATM(1000)
    result = atm.withdraw(500)
    assert result == 500

def test_check_balance_positive():
    atm = ATM(1000)
    result = atm.check_balance()
    assert result == 1000

def test_withdraw_negative():
    atm = ATM(1000)
    result = atm.withdraw(-500)
    assert result == -500

def test_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == -100

def test_check_balance_zero():
    atm = ATM()
    result = atm.check_balance()
    assert result == 0

def test_withdraw_zero():
    atm = ATM(1000)
    result = atm.withdraw(0)
    assert result == 0

def test_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0