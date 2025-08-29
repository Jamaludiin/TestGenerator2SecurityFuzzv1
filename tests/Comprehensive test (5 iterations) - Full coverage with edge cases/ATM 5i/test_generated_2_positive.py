from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_positive_deposit():
    atm = ATM()
    result = atm.deposit(100)
    assert result == 100, "Deposit amount not correctly added to balance"

def test_positive_deposit_multiple_times():
    atm = ATM()
    atm.deposit(50)
    atm.deposit(75)
    result = atm.check_balance()
    assert result == 125, "Multiple deposits not correctly added to balance"

def test_positive_withdraw():
    atm = ATM(100)
    result = atm.withdraw(50)
    assert result == 50, "Withdrawal amount not correctly subtracted from balance"

def test_positive_withdraw_multiple_times():
    atm = ATM(100)
    atm.withdraw(25)
    atm.withdraw(75)
    result = atm.check_balance()
    assert result == 0, "Multiple withdrawals not correctly subtracted from balance"

def test_positive_check_balance():
    atm = ATM(100)
    result = atm.check_balance()
    assert result == 100, "Balance not correctly returned"

def test_positive_deposit_large_amount():
    atm = ATM()
    result = atm.deposit(1000000)
    assert result == 1000000, "Larger deposit amount not correctly added to balance"

def test_positive_withdraw_large_amount():
    atm = ATM(1000000)
    result = atm.withdraw(500000)
    assert result == 500000, "Larger withdrawal amount not correctly subtracted from balance"

def test_positive_multiple_operations():
    atm = ATM(100)
    atm.deposit(50)
    atm.withdraw(25)
    atm.deposit(75)
    result = atm.check_balance()
    assert result == 100, "Multiple operations not correctly updating balance"