from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_deposit_overflow_protection():
    student_grader = StudentGradingSystem()
    large_amount = 2**31 - 1  
    result = student_grader.add_grade("Student", large_amount)
    assert result == large_amount

def test_withdraw_boundary_conditions():
    student_grader = StudentGradingSystem(100)
    assert student_grader.get_grade("Student") == 100  
    student_grader.add_grade("Student", 100)  
    assert student_grader.get_grade("Student") == 100   
    student_grader.add_grade("Student", 100)  
    with pytest.raises(TypeError):
        student_grader.add_grade("Student", 101)  

def test_input_validation():
    student_grader = StudentGradingSystem()
    with pytest.raises(TypeError):
        student_grader.add_grade("Student", -1)
    with pytest.raises(TypeError):
        student_grader.add_grade("Student", 0)
    with pytest.raises(TypeError):
        student_grader.add_grade(123, 85)  
    with pytest.raises(TypeError):
        student_grader.add_grade("Student", "invalid_grade")

def test_state_consistency():
    student_grader = StudentGradingSystem(100)
    initial_grade = student_grader.get_grade("Student")
    student_grader.add_grade("Student", 50)
    student_grader.add_grade("Student", -25)
    expected_grade = initial_grade + 50 - 25
    assert student_grader.get_grade("Student") == expected_grade

def test_grading_security():
    student_grader = StudentGradingSystem()
    with pytest.raises(TypeError):
        student_grader.add_grade("Student", "invalid_grade")
    with pytest.raises(TypeError):
        student_grader.add_grade(123, 85)  
    student_grader.add_grade("Student1", 0)  
    student_grader.add_grade("Student2", 100)  
    student_grader.add_grade("Student3", 85)
    original_grade = student_grader.get_grade("Student3")
    student_grader.add_grade("Student3", 90)  
    updated_grade = student_grader.get_grade("Student3")
    assert updated_grade == 90
    assert updated_grade != original_grade

def test_grading_input_sanitization():
    student_grader = StudentGradingSystem()
    malicious_inputs = [None, [], {}, "", "NaN", "Infinity"]
    for input_val in malicious_inputs:
        with pytest.raises(TypeError):
            student_grader.add_grade("Student", input_val)