from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_deposit_large_amount():
    grading_system = StudentGradingSystem()
    large_amount = 999999999
    result = grading_system.deposit(large_amount)
    assert result == large_amount
    assert grading_system.check_balance() == large_amount

def test_withdraw_exact_balance():
    grading_system = StudentGradingSystem(100)
    result = grading_system.withdraw(100)
    assert result == 0
    assert grading_system.check_balance() == 0

def test_multiple_operations():
    grading_system = StudentGradingSystem()
    grading_system.deposit(100)
    grading_system.withdraw(30)
    grading_system.deposit(50)
    grading_system.withdraw(20)
    assert grading_system.check_balance() == 100

def test_balance_consistency():
    grading_system = StudentGradingSystem(200)
    initial_balance = grading_system.check_balance()
    grading_system.deposit(100)
    grading_system.withdraw(50)
    final_balance = grading_system.check_balance()
    assert final_balance == initial_balance + 100 - 50

def test_grading_edge_cases():
    grading_system = StudentGradingSystem()
    grading_system.add_grade("Student1", 0)
    grading_system.add_grade("Student2", 100)
    grading_system.add_grade("Student3", 90)  
    grading_system.add_grade("Student4", 89)  
    grading_system.add_grade("Student5", 80)  
    grading_system.add_grade("Student6", 79)  
    
    assert grading_system.get_letter_grade("Student1") == "F"
    assert grading_system.get_letter_grade("Student2") == "A"
    assert grading_system.get_letter_grade("Student3") == "A"
    assert grading_system.get_letter_grade("Student4") == "B"
    assert grading_system.get_letter_grade("Student5") == "B"
    assert grading_system.get_letter_grade("Student6") == "C"

def test_grading_boundary_values():
    grading_system = StudentGradingSystem()
    grading_system.add_grade("A_Student", 90)
    grading_system.add_grade("B_Student", 80)
    grading_system.add_grade("C_Student", 70)
    grading_system.add_grade("D_Student", 60)
    grading_system.add_grade("F_Student", 59)
    
    assert grading_system.get_letter_grade("A_Student") == "A"
    assert grading_system.get_letter_grade("B_Student") == "B"
    assert grading_system.get_letter_grade("C_Student") == "C"
    assert grading_system.get_letter_grade("D_Student") == "D"
    assert grading_system.get_letter_grade("F_Student") == "F"