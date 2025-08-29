from targets.ATMSimulation import *
import pytest
from atm import ATM

def test_atm_initialization_with_default_balance():
    atm = ATM()
    assert atm.check_balance() == 0

def test_atm_initialization_with_custom_balance():
    atm = ATM(100)
    assert atm.check_balance() == 100

def test_atm_deposit_with_positive_amount():
    atm = ATM(0)
    new_balance = atm.deposit(100)
    assert new_balance == 100

def test_atm_deposit_with_multiple_transactions():
    atm = ATM(0)
    atm.deposit(100)
    new_balance = atm.deposit(50)
    assert new_balance == 150

def test_atm_withdrawal_with_sufficient_funds():
    atm = ATM(100)
    new_balance = atm.withdraw(50)
    assert new_balance == 50

def test_atm_withdrawal_with_multiple_transactions():
    atm = ATM(100)
    atm.withdraw(20)
    new_balance = atm.withdraw(30)
    assert new_balance == 50

def test_atm_check_balance_after_multiple_transactions():
    atm = ATM(0)
    atm.deposit(100)
    atm.withdraw(20)
    assert atm.check_balance() == 80

def test_atm_check_balance_with_initial_custom_balance():
    atm = ATM(500)
    assert atm.check_balance() == 500