from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_positive():
    atm = ATM()
    result = atm.deposit(100)
    assert result == 100

def test_deposit_multiple():
    atm = ATM()
    atm.deposit(100)
    atm.deposit(200)
    result = atm.deposit(50)
    assert result == 350

def test_withdraw_positive():
    atm = ATM(1000)
    result = atm.withdraw(500)
    assert result == 500

def test_withdraw_insufficient_funds():
    atm = ATM(100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_check_balance():
    atm = ATM(500)
    result = atm.check_balance()
    assert result == 500

def test_check_balance_zero():
    atm = ATM(0)
    result = atm.check_balance()
    assert result == 0

def test_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0

def test_withdraw_zero():
    atm = ATM(1000)
    result = atm.withdraw(0)
    assert result == 1000

def test_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_withdraw_negative():
    atm = ATM(1000)
    result = atm.withdraw(-500)
    assert result == "Invalid withdrawal amount"

def test_deposit_large_amount():
    atm = ATM()
    result = atm.deposit(1000000000)
    assert result == 1000000000

def test_withdraw_large_amount():
    atm = ATM(1000000000)
    result = atm.withdraw(1000000000)
    assert result == 0

def test_check_balance_invalid_atm():
    atm = None
    result = atm.check_balance()
    assert result is None

def test_deposit_atm_invalid():
    atm = None
    result = atm.deposit(100)
    assert result is None

def test_withdraw_atm_invalid():
    atm = None
    result = atm.withdraw(100)
    assert result is None