from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_security_deposit_valid_amount():
    atm = ATM()
    assert atm.deposit(100) == 100
    assert atm.check_balance() == 100

def test_security_deposit_invalid_amount():
    atm = ATM()
    assert atm.deposit(0) == "Invalid deposit amount"
    assert atm.check_balance() == 0
    assert atm.deposit(-100) == "Invalid deposit amount"
    assert atm.check_balance() == 0

def test_security_deposit_large_amount():
    atm = ATM()
    atm.deposit(1000)
    assert atm.check_balance() == 1000
    atm.deposit(1000000)
    assert atm.check_balance() == 1010000  # Corrected expected balance

def test_security_withdraw_valid_amount():
    atm = ATM(100)  # Initialize with a valid balance
    assert atm.withdraw(50) == 50
    assert atm.check_balance() == 50

def test_security_withdraw_invalid_amount():
    atm = ATM(100)
    assert atm.withdraw(0) == "Invalid withdrawal amount"
    assert atm.check_balance() == 100
    assert atm.withdraw(-50) == "Invalid withdrawal amount"
    assert atm.check_balance() == 100

def test_security_withdraw_insufficient_funds():
    atm = ATM(100)
    assert atm.withdraw(150) == "Insufficient funds"
    assert atm.check_balance() == 100

def test_security_check_balance_valid_state():
    atm = ATM(100)
    assert atm.check_balance() == 100
    atm.deposit(50)
    assert atm.check_balance() == 150
    atm.withdraw(20)
    assert atm.check_balance() == 130

def test_security_check_balance_invalid_state():
    atm = ATM()
    assert atm.check_balance() == 0


