from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_edge_case_deposit_non_positive_amount():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_edge_case_deposit_zero_amount():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0

def test_edge_case_withdraw_non_positive_amount():
    atm = ATM()
    result = atm.withdraw(-100)
    assert result == "Invalid withdrawal amount"

def test_edge_case_withdraw_zero_amount():
    atm = ATM()
    result = atm.withdraw(0)
    assert result == 0

def test_edge_case_withdraw_insufficient_funds():
    atm = ATM(balance=100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_edge_case_check_balance_non_initialized_atm():
    try:
        atm = ATM()
        atm.check_balance()  # Indentation corrected
        assert False, "Expected an AttributeError"
    except AttributeError:
        assert True

def test_edge_case_check_balance_initialized_atm():
    atm = ATM(balance=100)
    result = atm.check_balance()  # Indentation corrected
    assert result == 100

def test_edge_case_deposit_large_amount():
    atm = ATM()
    initial_balance = atm.check_balance()  # Indentation corrected
    result = atm.deposit(10000)
    final_balance = atm.check_balance()  # Indentation corrected
    assert result == final_balance - initial_balance

def test_edge_case_withdraw_large_amount():
    atm = ATM(balance=10000)
    initial_balance = atm.check_balance()  # Indentation corrected
    result = atm.withdraw(1000)
    final_balance = atm.check_balance()  # Indentation corrected
    assert result == final_balance - initial_balance

def test_edge_case_deposit_and_withdraw_same_amount():
    atm = ATM()
    initial_balance = atm.check_balance()  # Indentation corrected
    result = atm.deposit(100)
    final_deposit_balance = atm.check_balance()  # Indentation corrected
    result = atm.withdraw(100)
    final_withdraw_balance = atm.check_balance()  # Indentation corrected
    assert final_deposit_balance - initial_balance == 100
    assert final_withdraw_balance - final_deposit_balance == -100