from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_negative_amount():
    atm = ATM(100)
    result = atm.deposit(-50)
    assert result == "Invalid deposit amount"

def test_withdraw_negative_amount():
    atm = ATM(100)
    result = atm.withdraw(-20)
    assert result == "Invalid withdrawal amount"

def test_withdraw_insufficient_funds():
    atm = ATM(100)
    result = atm.withdraw(150)
    assert result == "Insufficient funds"