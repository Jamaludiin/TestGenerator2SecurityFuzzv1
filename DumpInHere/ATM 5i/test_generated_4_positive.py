from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_initialization():

    atm = ATM()
    assert atm is not None
    assert atm.balance == 0

def test_atm_deposit():

    atm = ATM()
    result = atm.deposit(100)
    assert result == 100
    assert atm.balance == 100

def test_atm_withdraw():

    atm = ATM(100)
    result = atm.withdraw(50)
    assert result == 50
    assert atm.balance == 50

def test_atm_check_balance():

    atm = ATM(200)
    assert atm.check_balance() == 200