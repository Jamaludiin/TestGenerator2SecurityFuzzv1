from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_negative_amount():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_withdraw_negative_amount():
    atm = ATM(100)
    result = atm.withdraw(-50)
    assert result == "Invalid withdrawal amount"

def test_withdraw_exceeds_balance():
    atm = ATM(100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_deposit_and_withdraw_zero_amount():
    atm = ATM()
    atm.deposit(0)
    atm.withdraw(0)
    assert atm.check_balance() == 0

def test_check_balance():
    atm = ATM()
    result = atm.check_balance()
    assert result == 0

def test_invalid_input_type():
    atm = ATM()
    result = atm.deposit("abc")
    assert result == "Invalid deposit amount"
    result = atm.withdraw("def")
    assert result == "Invalid withdrawal amount"