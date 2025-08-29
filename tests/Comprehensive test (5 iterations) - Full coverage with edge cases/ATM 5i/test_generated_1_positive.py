from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_positive_init():
    atm = ATM()
    assert atm.balance == 0

def test_atm_positive_init_with_balance():
    atm = ATM(100)
    assert atm.balance == 100

def test_atm_positive_deposit():
    atm = ATM()
    atm.deposit(100)
    assert atm.balance == 100

def test_atm_positive_deposit_multiple_times():
    atm = ATM()
    atm.deposit(100)
    atm.deposit(200)
    assert atm.balance == 300

def test_atm_positive_withdraw():
    atm = ATM(100)
    atm.withdraw(50)
    assert atm.balance == 50

def test_atm_positive_withdraw_multiple_times():
    atm = ATM(100)
    atm.withdraw(50)
    atm.withdraw(50)
    assert atm.balance == 0

def test_atm_positive_check_balance():
    atm = ATM(100)
    assert atm.check_balance() == 100

def test_atm_positive_edge_cases_deposit_zero():
    atm = ATM()
    atm.deposit(0)
    assert atm.balance == 0

def test_atm_positive_edge_cases_withdraw_zero():
    atm = ATM(100)
    atm.withdraw(0)
    assert atm.balance == 100

def test_atm_positive_edge_cases_deposit_max_float():
    atm = ATM()
    atm.deposit(3.4028235677973366e+38)
    assert atm.balance > 0

def test_atm_positive_edge_cases_withdraw_max_float():
    atm = ATM(3.4028235677973366e+38)
    atm.withdraw(3.4028235677973366e+38)
    assert atm.balance == 0

def test_atm_positive_edge_cases_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)
    assert result == "Invalid deposit amount"

def test_atm_positive_edge_cases_withdraw_negative():
    atm = ATM(100)
    result = atm.withdraw(-50)
    assert result == "Invalid withdrawal amount"

def test_atm_positive_edge_cases_insufficient_funds():
    atm = ATM(100)
    result = atm.withdraw(200)
    assert result == "Insufficient funds"

def test_atm_positive_performance_large_deposits():
    atm = ATM()
    for _ in range(10000):
        atm.deposit(10)
    assert atm.balance == 100000

def test_atm_positive_performance_largewithdrawals():
    atm = ATM(100000)
    for _ in range(10000):
        atm.withdraw(10)
    assert atm.balance == 0