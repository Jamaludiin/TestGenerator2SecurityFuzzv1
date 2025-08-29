from targets.ATMSimulation import *
from targets.ATMSimulation import ATM
import pytest

def test_input_validation_deposit():
    atm = ATM()
    
    assert atm.deposit('abc') == "Invalid deposit amount"
    
    assert atm.deposit(-10) == "Invalid deposit amount"
    
    assert atm.deposit(0) == atm.check_balance()

def test_input_validation_withdraw():
    atm = ATM()
    
    assert atm.withdraw('abc') == "Invalid withdrawal amount"
    
    assert atm.withdraw(-10) == "Invalid withdrawal amount"
    
    assert atm.withdraw(0) == atm.check_balance()

def test_security_vulnerability_insufficient_funds():
    atm = ATM(balance=10)
    
    assert atm.withdraw(20) == "Insufficient funds"

def test_data_sanitization():
    atm = ATM()
    
    atm.deposit(1000000000)
    
    atm.withdraw(1000000000)
    
    assert atm.check_balance() >= 0

def test_error_handling_deposit():
    atm = ATM()
    
    with pytest.raises(AttributeError):
        atm.invalid_method()

def test_error_handling_withdraw():
    atm = ATM()
    
    with pytest.raises(AttributeError):
        atm.invalid_method()

def test_auth_and_authorization():
    atm = ATM()
    
    assert atm.deposit(10)
    
    assert atm.withdraw(10)
    
    assert atm.check_balance()