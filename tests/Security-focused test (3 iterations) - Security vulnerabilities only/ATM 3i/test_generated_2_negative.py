from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit_invalid_amount():
    atm = ATM()
    assert atm.deposit(-10) == "Invalid deposit amount"

def test_negative_withdraw_invalid_amount():
    atm = ATM()
    assert atm.withdraw(-10) == "Invalid withdrawal amount"

def test_negative_withdraw_insufficient_funds():
    atm = ATM()
    balance = atm.deposit(100)
    assert atm.withdraw(1000) == "Insufficient funds"

def test_negative_check_balance_invalid_input():
    atm = ATM()
    try:
        atm.check_balance("invalid_input")
        assert False, "Expected ValueError"
    except ValueError:
        assert True

def test_negative_deposit_large_amount():
    atm = ATM()
    atm.deposit(1000000000)
    assert atm.balance <= 1000000000

def test_negative_withdraw_large_amount():
    atm = ATM(1000000000)
    atm.withdraw(100000000)
    assert atm.balance >= 900000000