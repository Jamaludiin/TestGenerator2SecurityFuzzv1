from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_edge_case_init():
    atm = ATM()
    assert atm.balance == 0  # Initialize account with $0
    atm = ATM(1000)  # Initialize account with $1000
    assert atm.balance == 1000  # Check if balance updated correctly

def test_edge_case_deposit_minimum():
    atm = ATM()
    result = atm.deposit(0)  # Attempt to deposit $0
    assert result == "Invalid deposit amount"  # Check if invalid amount handled correctly

def test_edge_case_deposit_maximum():
    atm = ATM()
    result = atm.deposit(float('inf'))  # Attempt to deposit infinity
    assert result > atm.balance  # Check if balance updated correctly for maximum deposit

def test_edge_case_deposit_negative():
    atm = ATM()
    result = atm.deposit(-100)  # Attempt to deposit negative amount
    assert result == "Invalid deposit amount"  # Check if invalid amount handled correctly

def test_edge_case_withdraw_minimum():
    atm = ATM(1000)  # Initialize account with $1000
    result = atm.withdraw(0)  # Attempt to withdraw $0
    assert result == 1000  # Check if balance updated correctly for minimum withdrawal

def test_edge_case_withdraw_maximum():
    atm = ATM(1000)  # Initialize account with $1000
    result = atm.withdraw(float('inf'))  # Attempt to withdraw infinity
    assert result < atm.balance  # Check if balance updated correctly for maximum withdrawal

def test_edge_case_withdraw_insufficient_funds():
    atm = ATM(1000)  # Initialize account with $1000
    result = atm.withdraw(2000)  # Attempt to withdraw more than available balance
    assert result == "Insufficient funds"  # Check if insufficient funds handled correctly

def test_edge_case_check_balance():
    atm = ATM(1000)  # Initialize account with $1000
    result = atm.check_balance()  # Check account balance
    assert result == 1000  # Check if balance returned correctly