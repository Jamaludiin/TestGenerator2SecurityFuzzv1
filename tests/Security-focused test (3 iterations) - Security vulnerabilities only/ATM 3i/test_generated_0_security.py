from targets.ATMSimulation import *
from targets.ATMSimulation import ATM
import pytest

def test_deposit_type_safety():
    atm = ATM()
    with pytest.raises(TypeError):
        atm.deposit("abc")

def test_withdraw_input_validation():
    atm = ATM(100)
    assert atm.withdraw(-1) == "Insufficient funds"
    assert atm.withdraw("abc") == "Insufficient funds"  

def test_check_balance_boundary_conditions():
    atm = ATM()
    assert atm.check_balance() == 0
    atm.deposit(200)
    assert atm.check_balance() == 200
    atm.withdraw(200)
    assert atm.check_balance() == 0

def test_deposit_error_handling():
    atm = ATM()
    assert atm.deposit(200) == 200
    assert atm.deposit(-1) == "Invalid deposit amount"
    assert atm.deposit("200") == 200  

def test_withdraw_error_handling():
    atm = ATM(100)
    assert atm.withdraw(100) == 0
    assert atm.withdraw(-1) == "Invalid withdrawal amount"
    assert atm.withdraw("100") == 0