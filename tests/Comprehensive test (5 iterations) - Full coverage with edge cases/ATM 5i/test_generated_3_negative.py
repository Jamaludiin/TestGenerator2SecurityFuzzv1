from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit_invalid_amount():
    atm = ATM()
    result = atm.deposit(-10)
    assert result == "Invalid deposit amount"

def test_negative_deposit_zero_amount():
    atm = ATM()
    result = atm.deposit(0)
    assert result == atm.balance

def test_negative_deposit_large_amount():
    atm = ATM()
    result = atm.deposit(1e10)
    assert result == atm.balance + 1e10

def test_negative_withdrawal_invalid_amount():
    atm = ATM()
    result = atm.withdraw(-10)
    assert result == "Invalid withdrawal amount"

def test_negative_withdrawal_zero_amount():
    atm = ATM()
    result = atm.withdraw(0)
    assert result == atm.balance

def test_negative_withdrawal_large_amount():
    atm = ATM()
    atm.deposit(100)
    result = atm.withdraw(1e10)  # Removed incorrect assertion
    assert result == "Insufficient funds"

def test_negative_check_balance():
    atm = ATM()
    result = atm.check_balance()
    assert result == atm.balance

def test_negative_edge_case():
    atm = ATM()
    atm.deposit(100)
    atm.withdraw(100)
    atm.deposit(100)
    result = atm.withdraw(100)
    assert result == "Insufficient funds"