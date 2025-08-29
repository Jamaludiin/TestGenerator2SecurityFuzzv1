from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_positive():
    atm = ATM()
    assert atm.deposit(100) == 100
    assert atm.balance == 100

def test_deposit_zero():
    atm = ATM()
    assert atm.deposit(0) == 0
    assert atm.balance == 0

def test_deposit_negative():
    atm = ATM()
    assert atm.deposit(-100) == "Invalid deposit amount"
    assert atm.balance == 0

def test_deposit_large():
    atm = ATM()
    assert atm.deposit(1000000000) == 1000000000
    assert atm.balance == 1000000000

def test_withdraw_positive():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.withdraw(50) == 50
    assert atm.balance == 50

def test_withdraw_zero():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.withdraw(0) == 100
    assert atm.balance == 100

def test_withdraw_negative():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.withdraw(-50) == "Invalid withdrawal amount"
    assert atm.balance == 100

def test_withdraw_large():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.withdraw(150) == "Insufficient funds"
    assert atm.balance == 100

def test_withdraw_insufficient():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.withdraw(150) == "Insufficient funds"
    assert atm.balance == 100

def test_check_balance():
    atm = ATM(100)  # Initialize ATM with balance
    assert atm.check_balance() == 100

def test_check_balance_zero():
    atm = ATM()  # Initialize ATM with default balance
    assert atm.check_balance() == 0

#Note: I added comments to initialize the ATM object with a balance in the 'withdraw' and 'check_balance' test cases. This is to ensure that the test cases cover the expected scenarios.