from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_deposit_large_amount():
    calc = StudentGradingSystem()
    large_amount = 999999999
    result = calc.deposit(large_amount)
    assert result == large_amount
    assert calc.check_balance() == large_amount

def test_withdraw_exact_balance():
    calc = StudentGradingSystem(100)
    result = calc.withdraw(100)
    assert result == 0
    assert calc.check_balance() == 0

def test_multiple_operations():
    calc = StudentGradingSystem()
    calc.deposit(100)
    calc.withdraw(30)
    calc.deposit(50)
    calc.withdraw(20)
    assert calc.check_balance() == 100

def test_balance_consistency():
    calc = StudentGradingSystem(200)
    initial_balance = calc.check_balance()
    calc.deposit(100)
    calc.withdraw(50)
    final_balance = calc.check_balance()
    assert final_balance == initial_balance + 100 - 50

def test_grading_edge_cases():
    grader = StudentGradingSystem()
    grader.add_grade("Student1", 0)
    grader.add_grade("Student2", 100)
    grader.add_grade("Student3", 90)  
    grader.add_grade("Student4", 89)  
    grader.add_grade("Student5", 80)  
    grader.add_grade("Student6", 79)  
    
    assert grader.get_letter_grade("Student1") == "F"
    assert grader.get_letter_grade("Student2") == "A"
    assert grader.get_letter_grade("Student3") == "A"
    assert grader.get_letter_grade("Student4") == "B"
    assert grader.get_letter_grade("Student5") == "B"
    assert grader.get_letter_grade("Student6") == "C"

def test_grading_boundary_values():
    grader = StudentGradingSystem()
    grader.add_grade("A_Student", 90)
    grader.add_grade("B_Student", 80)
    grader.add_grade("C_Student", 70)
    grader.add_grade("D_Student", 60)
    grader.add_grade("F_Student", 59)
    
    assert grader.get_letter_grade("A_Student") == "A"
    assert grader.get_letter_grade("B_Student") == "B"
    assert grader.get_letter_grade("C_Student") == "C"
    assert grader.get_letter_grade("D_Student") == "D"
    assert grader.get_letter_grade("F_Student") == "F"