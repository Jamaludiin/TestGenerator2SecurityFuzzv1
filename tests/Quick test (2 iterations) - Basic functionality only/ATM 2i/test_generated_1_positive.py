from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_positive():
    atm = ATM()
    assert atm.deposit(100) == 100

def test_withdraw_positive():
    atm = ATM(100)  # Assuming ATM expects an initial balance
    assert atm.withdraw(50) == 50

def test_check_balance_positive():
    atm = ATM(100)
    assert atm.check_balance() == 100