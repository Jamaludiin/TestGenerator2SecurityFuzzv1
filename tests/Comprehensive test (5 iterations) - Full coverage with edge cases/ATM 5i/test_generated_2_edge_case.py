from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_atm_init():
    atm = ATM()
    assert atm.balance == 0
    atm = ATM(100)
    assert atm.balance == 100

def test_deposit_edge_cases():
    atm = ATM()
    assert atm.deposit(-10) == "Invalid deposit amount"
    atm = ATM(10)
    assert atm.deposit(0) == 10
    atm = ATM(10)
    assert atm.deposit(100) == 110
    atm = ATM(10)
    assert atm.deposit(1000) == "Invalid deposit amount"

def test_withdraw_edge_cases():
    atm = ATM(100)
    assert atm.withdraw(-10) == "Invalid withdrawal amount"
    atm = ATM(100)
    assert atm.withdraw(0) == 100
    atm = ATM(100)
    assert atm.withdraw(100) == 0
    atm = ATM(100)
    assert atm.withdraw(200) == "Insufficient funds"

def test_check_balance_edge_cases():
    atm = ATM()
    assert atm.check_balance() == 0
    atm = ATM(100)
    assert atm.check_balance() == 100

def test_edge_case_deposit_and_withdraw():
    atm = ATM(100)
    assert atm.deposit(50) == 150
    assert atm.withdraw(20) == 130
    assert atm.withdraw(30) == "Insufficient funds"

def test_edge_case_withdraw_then_deposit():
    atm = ATM(100)
    assert atm.withdraw(50) == 50
    assert atm.deposit(75) == 125
    assert atm.withdraw(150) == "Insufficient funds"

def test_edge_case_deposit_and_withdraw_multiple_times():
    atm = ATM(100)
    atm.deposit(50)
    atm.deposit(100)
    atm.withdraw(20)
    atm.withdraw(50)
    assert atm.check_balance() == 130