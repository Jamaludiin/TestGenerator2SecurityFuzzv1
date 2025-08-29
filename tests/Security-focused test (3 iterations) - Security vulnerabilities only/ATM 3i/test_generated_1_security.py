from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_input_validation():
    atm = ATM()
    assert atm.deposit(-10) == "Invalid deposit amount"
    assert atm.deposit(0) == atm.balance
    assert atm.deposit(10) == atm.balance + 10

def test_withdraw_input_validation():
    atm = ATM(100)
    assert atm.withdraw(-10) == "Invalid withdrawal amount"
    assert atm.withdraw(0) == atm.balance
    assert atm.withdraw(100) == 0
    assert atm.withdraw(150) == "Insufficient funds"

def test_check_balance():
    atm = ATM(100)
    assert atm.check_balance() == 100
    atm.deposit(50)
    assert atm.check_balance() == 150

def test_deposit_large_amount():
    atm = ATM()
    large_amount = 1000000000
    assert atm.deposit(large_amount) == atm.balance
    assert atm.balance == large_amount

def test_withdraw_large_amount():
    atm = ATM(1000000000)
    large_amount = 1000000000
    assert atm.withdraw(large_amount) == 0


