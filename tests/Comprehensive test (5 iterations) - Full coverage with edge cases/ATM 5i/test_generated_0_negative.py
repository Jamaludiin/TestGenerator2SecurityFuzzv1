from targets.ATMSimulation import *
import pytest
from targets.ATMSimulation import ATM

def test_negative_deposit_insufficient_arguments():
    """Test case to check negative deposit insufficient arguments"""
    atm = ATM()
    assert atm.deposit() == atm.balance  # Expected an indented block
    assert atm.deposit(-1) == "Invalid deposit amount"  # Expected an indented block

def test_negative_withdraw_insufficient_arguments():
    """Test case to check negative withdraw insufficient arguments"""
    atm = ATM()
    assert atm.withdraw() == "Invalid withdrawal amount"  # Expected an indented block
    atm.deposit(100)  # Expected an indented block
    assert atm.withdraw(200) == "Insufficient funds"  # Expected an indented block

def test_negative_check_balance_insufficient_arguments():
    """Test case to check negative check balance insufficient arguments"""
    atm = ATM()
    assert atm.check_balance() == atm.balance  # Expected an indented block

def test_negative_deposit_zero_amount():
    """Test case to check negative deposit zero amount"""
    atm = ATM()
    atm.deposit(100)  # Expected an indented block
    assert atm.deposit(0) == atm.balance  # Expected an indented block

def test_negative_withdraw_zero_amount():
    """Test case to check negative withdraw zero amount"""
    atm = ATM()
    atm.deposit(100)  # Expected an indented block
    assert atm.withdraw(0) == atm.balance  # Expected an indented block

def test_negative_check_balance_zero_balance():
    """Test case to check negative check balance zero balance"""
    atm = ATM(0)
    assert atm.check_balance() == 0  # Expected an indented block

def test_negative_deposit_negative_amount():
    """Test case to check negative deposit negative amount"""
    atm = ATM()
    assert atm.deposit(-100) == "Invalid deposit amount"  # Expected an indented block

def test_negative_withdraw_negative_amount():
    """Test case to check negative withdraw negative amount"""
    atm = ATM()
    atm.deposit(100)  # Expected an indented block
    assert atm.withdraw(-100) == "Invalid withdrawal amount"  # Expected an indented block

def test_negative_check_balance_negative_balance():
    """Test case to check negative check balance negative balance"""
    atm = ATM(-100)
    assert atm.check_balance() == -100  # Expected an indented block