from targets.ATMSimulation import *
from targets.ATMSimulation import ATM
import pytest

@pytest.mark.edge_case
def test_edge_case_deposit_zero():
    atm = ATM()
    result = atm.deposit(0)
    assert result == 0
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_deposit_max_int():
    atm = ATM()
    max_int = 2**31 - 1
    result = atm.deposit(max_int)
    assert result == max_int
    assert atm.balance == max_int

@pytest.mark.edge_case
def test_edge_case_deposit_negative():
    atm = ATM()
    result = atm.deposit(-1)
    assert result == "Invalid deposit amount"
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_withdraw_zero():
    atm = ATM()
    result = atm.withdraw(0)
    assert result == 0
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_withdraw_max_balance():
    atm = ATM(balance=2**31 - 1)
    result = atm.withdraw(2**31 - 1)
    assert result == 0
    assert atm.balance == 2**31 - 1

@pytest.mark.edge_case
def test_edge_case_withdraw_negative():
    atm = ATM()
    result = atm.withdraw(-1)
    assert result == "Invalid withdrawal amount"
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_insufficient_funds():
    atm = ATM(balance=0)
    result = atm.withdraw(1)
    assert result == "Insufficient funds"
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_check_balance_zero():
    atm = ATM()
    result = atm.check_balance()
    assert result == 0
    assert atm.balance == 0

@pytest.mark.edge_case
def test_edge_case_check_balance_max_int():
    atm = ATM(balance=2**31 - 1)
    result = atm.check_balance()
    assert result == 2**31 - 1
    assert atm.balance == 2**31 - 1