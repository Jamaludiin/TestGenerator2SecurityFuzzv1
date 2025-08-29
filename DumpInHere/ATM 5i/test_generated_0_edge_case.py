from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_large_amounts():

    atm = ATM()
    large_amount = 999999999
    result = atm.deposit(large_amount)
    assert result == large_amount
    assert atm.balance == large_amount

def test_atm_exact_balance():

    atm = ATM(100)
    result = atm.withdraw(100)
    assert result == 0
    assert atm.balance == 0