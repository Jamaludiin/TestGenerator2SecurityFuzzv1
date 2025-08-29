from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_deposit_negative():

    atm = ATM()
    result = atm.deposit(-50)
    assert result == "Invalid deposit amount"

def test_atm_withdraw_negative():

    atm = ATM(100)
    result = atm.withdraw(-30)
    assert result == "Invalid withdrawal amount"

def test_atm_withdraw_insufficient():

    atm = ATM(50)
    result = atm.withdraw(100)
    assert result == "Insufficient funds"