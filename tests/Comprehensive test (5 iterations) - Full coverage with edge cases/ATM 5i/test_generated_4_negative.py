from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit_zero_amount():
    atm = ATM()
    result = atm.deposit(0)
    assert result == "Invalid deposit amount"

def test_negative_deposit_negative_amount():
    atm = ATM()
    result = atm.deposit(-10)
    assert result == "Invalid deposit amount"

def test_negative_deposit_large_amount():
    atm = ATM()
    atm.balance = float('inf')
    result = atm.deposit(1000000000)
    assert result == 1000000000

def test_negative_withdraw_zero_amount():
    atm = ATM()
    result = atm.withdraw(0)
    assert result == "Invalid withdrawal amount"

def test_negative_withdraw_negative_amount():
    atm = ATM()
    result = atm.withdraw(-10)
    assert result == "Invalid withdrawal amount"

def test_negative_withdraw_large_amount():
    atm = ATM()
    atm.balance = float('inf')
    result = atm.withdraw(1000000000)
    assert result == float('-inf')

def test_negative_check_balance_zero():
    atm = ATM()
    result = atm.check_balance()
    assert result == 0

def test_negative_check_balance_negative():
    atm = ATM()
    atm.balance = -10
    result = atm.check_balance()
    assert result == -10