from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_overflow_protection():

    atm = ATM()
    large_amount = 2**31 - 1
    result = atm.deposit(large_amount)
    assert result == large_amount

def test_atm_input_validation():

    atm = ATM()


    assert atm.deposit(-1) == "Invalid deposit amount"
    assert atm.deposit(0) == "Invalid deposit amount"
    assert atm.withdraw(-1) == "Invalid withdrawal amount"
    assert atm.withdraw(0) == "Invalid withdrawal amount"