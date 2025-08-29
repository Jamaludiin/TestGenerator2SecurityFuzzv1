from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_ATM_positive_init():
    atm = ATM()
    assert atm.balance == 0

def test_ATM_positive_init_with_balance():
    atm = ATM(100)
    assert atm.balance == 100

def test_ATM_positive_deposit():
    atm = ATM()
    atm.deposit(100)
    assert atm.balance == 100

def test_ATM_positive_deposit_multiple_times():
    atm = ATM()
    atm.deposit(100)
    atm.deposit(200)
    assert atm.balance == 300

def test_ATM_positive_withdraw():
    atm = ATM(100)
    atm.withdraw(50)
    assert atm.balance == 50

def test_ATM_positive_withdraw_multiple_times():
    atm = ATM(100)
    atm.withdraw(50)
    atm.withdraw(30)
    assert atm.balance == 20

def test_ATM_positive_check_balance():
    atm = ATM(100)
    assert atm.check_balance() == 100

def test_ATM_positive_edge_cases_deposit():
    atm = ATM()
    assert atm.deposit(0) == 0
    assert atm.deposit(-100) == "Invalid deposit amount"

def test_ATM_positive_edge_cases_withdraw():
    atm = ATM(100)
    assert atm.withdraw(0) == 100
    assert atm.withdraw(-50) == "Invalid withdrawal amount"

def test_ATM_positive_edge_cases_insufficient_funds():
    atm = ATM(100)
    assert atm.withdraw(200) == "Insufficient funds"

def test_ATM_positive_check_balance_after_deposit_and_withdraw():
    atm = ATM(100)
    atm.deposit(50)
    atm.withdraw(20)
    assert atm.check_balance() == 130

def test_ATM_positive_check_balance_after_multiple_deposits_and_withdrawals():
    atm = ATM(100)
    atm.deposit(50)
    atm.deposit(20)
    atm.withdraw(10)
    atm.withdraw(30)
    assert atm.check_balance() == 80

def test_ATM_positive_check_balance_with_zero_balance():
    atm = ATM()
    assert atm.check_balance() == 0

def test_ATM_performance_large_deposit():
    atm = ATM()
    for i in range(1000):
        atm.deposit(100)
    assert atm.balance == 100000

def test_ATM_performance_large_withdrawal():
    atm = ATM(100000)
    for i in range(1000):
        atm.withdraw(100)
    assert atm.balance == 0

def test_ATM_performance_multiple_deposits_and_withdrawals():
    atm = ATM()
    for i in range(1000):
        atm.deposit(100)
        atm.withdraw(100)
    assert atm.balance == 0