from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_deposit_overflow_protection():
    grading_system = StudentGradingSystem()
    large_amount = 2**31 - 1  
    result = grading_system.add_grade("Student", large_amount)
    assert result == large_amount

def test_withdraw_boundary_conditions():
    grading_system = StudentGradingSystem(100)
    assert grading_system.get_grade("Student") == 100  
    grading_system.add_grade("Student", 100)  
    assert grading_system.get_grade("Student") == 100   
    grading_system.add_grade("Student", 100)  
    with pytest.raises(TypeError):
        grading_system.add_grade("Student", 101)  

def test_input_validation():
    grading_system = StudentGradingSystem()
    with pytest.raises(TypeError):
        grading_system.add_grade("Student", -1)
    with pytest.raises(TypeError):
        grading_system.add_grade("Student", 0)
    with pytest.raises(TypeError):
        grading_system.add_grade(None, 85)  
    with pytest.raises(TypeError):
        grading_system.add_grade("Student", None)

def test_state_consistency():
    grading_system = StudentGradingSystem(100)
    initial_grade = grading_system.get_grade("Student")
    grading_system.add_grade("Student", 50)
    grading_system.add_grade("Student", -25)
    expected_grade = initial_grade + 50 - 25
    assert grading_system.get_grade("Student") == expected_grade

def test_grading_security():
    grading_system = StudentGradingSystem()
    with pytest.raises(TypeError):
        grading_system.add_grade("Student", "invalid_grade")
    with pytest.raises(TypeError):
        grading_system.add_grade(123, 85)  
    grading_system.add_grade("Student1", 0)  
    grading_system.add_grade("Student2", 100)  
    grading_system.add_grade("Student3", 85)
    original_grade = grading_system.get_grade("Student3")
    grading_system.add_grade("Student3", 90)  
    updated_grade = grading_system.get_grade("Student3")
    assert updated_grade == 90
    assert updated_grade != original_grade

def test_grading_input_sanitization():
    grading_system = StudentGradingSystem()
    malicious_inputs = [None, [], {}, "", "NaN", "Infinity"]
    for input_val in malicious_inputs:
        with pytest.raises(TypeError):
            grading_system.add_grade("Student", input_val)