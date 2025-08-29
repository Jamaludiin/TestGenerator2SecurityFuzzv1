from targets import ATMSimulation
import pytest

@pytest.fixture
def atm():
    return ATMSimulation()

def test_deposit_positive(atm):
    # Test depositing positive amounts
    assert atm.deposit(100) == 100  # Initial balance after deposit
    atm.deposit(50)  # Update balance
    assert atm.deposit(200) == 250  # Updated balance after deposit

    atm.deposit(100)  # Update balance
    assert atm.deposit(50) == 300  # Updated balance after deposit

def test_deposit_edge(atm):
    # Test depositing edge cases
    assert atm.deposit(-50) == "Invalid deposit amount"  # Negative deposit
    assert atm.deposit(0) == atm.balance  # Zero deposit

def test_withdraw_positive(atm):
    # Test withdrawing positive amounts
    atm.deposit(100)  # Update balance
    assert atm.withdraw(50) == 50  # Updated balance after withdrawal
    atm.withdraw(100)  # Update balance
    assert atm.withdraw(200) == -150  # Insufficient funds after withdrawal

    atm.withdraw(50)  # Update balance
    assert atm.withdraw(50) == -200  # Updated balance after withdrawal

def test_withdraw_edge(atm):
    # Test withdrawing edge cases
    assert atm.withdraw(-50) == "Invalid withdrawal amount"  # Negative withdrawal
    atm.deposit(100)  # Update balance
    assert atm.withdraw(0) == 100  # Zero withdrawal
    atm.deposit(50)  # Update balance
    assert atm.withdraw(200) == "Insufficient funds"  # Insufficient funds

def test_check_balance_positive(atm):
    # Test checking balance for positive amounts
    atm.deposit(100)  # Update balance
    assert atm.check_balance() == 100  # Initial balance check
    atm.deposit(50)  # Update balance
    atm.withdraw(25)  # Update balance
    assert atm.check_balance() == 125  # Updated balance check

    atm.withdraw(100)  # Update balance
    assert atm.check_balance() == 0  # Final balance check

def test_check_balance_edge(atm):
    # Test checking balance for edge cases
    assert atm.check_balance() == 0  # Initial balance check

def test_performance(atm):
    # Test performance of ATMSimulation
    atm.deposit(1000000)  # Update balance
    assert atm.check_balance() == 1000000  # Initial balance check

    for _ in range(1000):
        atm.deposit(1)  # Update balance
    assert atm.check_balance() == 1001000  # Updated balance check after performance test