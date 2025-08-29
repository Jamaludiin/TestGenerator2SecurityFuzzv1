from targets.ATMSimulation import *
from targets.ATMSimulation import ATM
import pytest

def test_edge_case_deposit_non_positive_amount():
    atm = ATM()
    result = atm.deposit(-10)
    assert isinstance(result, str)
    assert result == "Invalid deposit amount"

def test_edge_case_deposit_zero_amount():
    atm = ATM()
    result = atm.deposit(0)
    assert isinstance(result, float)
    assert result == 0.0

def test_edge_case_deposit_positive_amount():
    atm = ATM()
    result = atm.deposit(10)
    assert isinstance(result, float)
    assert result == 10.0

def test_edge_case_withdraw_non_positive_amount():
    atm = ATM()
    result = atm.withdraw(-10)
    assert isinstance(result, str)
    assert result == "Invalid withdrawal amount"

def test_edge_case_withdraw_zero_amount():
    atm = ATM()
    result = atm.withdraw(0)
    assert isinstance(result, float)
    assert result == 0.0

def test_edge_case_withdraw_positive_amount_insufficient_funds():
    atm = ATM()
    result = atm.withdraw(10)
    assert isinstance(result, str)
    assert result == "Insufficient funds"

def test_edge_case_withdraw_positive_amount_sufficient_funds():
    atm = ATM(balance=10)
    result = atm.withdraw(5)
    assert isinstance(result, float)
    assert result == 5.0

def test_edge_case_check_balance():
    atm = ATM(balance=10)
    result = atm.check_balance()
    assert isinstance(result, float)
    assert result == 10.0