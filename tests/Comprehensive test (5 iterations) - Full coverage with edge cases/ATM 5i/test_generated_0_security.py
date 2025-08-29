from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_deposit_security_positive():
    atm = ATM()
    atm.deposit(100)
    assert atm.check_balance() == 100, "Deposit failed"
    assert atm.check_balance() == 100, "Balance not updated"

def test_deposit_security_negative():
    atm = ATM()
    assert atm.deposit(-100) == "Invalid deposit amount", "Deposit failed with invalid amount"
    assert atm.check_balance() == 0, "Balance not updated after invalid deposit"

def test_deposit_security_zero():
    atm = ATM()
    atm.deposit(0)
    assert atm.check_balance() == 0, "Deposit failed with zero amount"
    assert atm.check_balance() == 0, "Balance not updated after depositing zero"

def test_withdraw_security_positive():
    atm = ATM(100)
    atm.withdraw(50)
    assert atm.check_balance() == 50, "Withdrawal failed"
    assert atm.check_balance() == 50, "Balance not updated after withdrawal"

def test_withdraw_security_negative():
    atm = ATM(100)
    assert atm.withdraw(-50) == "Invalid withdrawal amount", "Withdrawal failed with invalid amount"
    assert atm.check_balance() == 100, "Balance not updated after invalid withdrawal"

def test_withdraw_security_zero():
    atm = ATM(100)
    atm.withdraw(0)
    assert atm.check_balance() == 100, "Withdrawal failed with zero amount"
    assert atm.check_balance() == 100, "Balance not updated after withdrawing zero"

def test_withdraw_security_insufficient_funds():
    atm = ATM(100)
    assert atm.withdraw(200) == "Insufficient funds", "Withdrawal failed with insufficient funds"
    assert atm.check_balance() == 100, "Balance not updated after withdrawal with insufficient funds"

def test_check_balance_security():
    atm = ATM(100)
    assert atm.check_balance() == 100, "Check balance failed"
    atm.deposit(50)
    assert atm.check_balance() == 150, "Check balance failed after deposit"
    atm.withdraw(50)
    assert atm.check_balance() == 100, "Check balance failed after withdrawal"