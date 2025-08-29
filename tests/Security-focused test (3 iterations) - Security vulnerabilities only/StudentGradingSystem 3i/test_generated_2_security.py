from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_input_validation():
    grader = Grader()
    assert grader.add_grade("student", 101) == "Invalid grade"
    assert grader.add_grade("student", -1) == "Invalid grade"
    assert grader.add_grade("student", "a") == "Invalid grade"

def test_type_safety():
    grader = Grader()
    assert grader.add_grade("student", 100) == "Grade added"
    assert grader.add_grade("student", "100") == "Grade added"
    assert grader.add_grade("student", None) == "Invalid grade"

def test_sql_injection():
    grader = Grader()
    assert grader.add_grade("student' OR 1=1 --", 100) == "Invalid grade"

def test_xss_attack():
    grader = Grader()
    assert grader.add_grade("<script>alert('XSS')</script>", 100) == "Grade added"

def test_buffer_overflow():
    grader = Grader()
    assert grader.add_grade("a" * 1000, 100) == "Invalid grade"

    