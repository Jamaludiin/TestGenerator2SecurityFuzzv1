from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_security_add_grade_valid_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", 90)
    assert result == "Grade added"
    assert grader.get_grade("John Doe") == 90

def test_security_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", -1)
    assert result == "Invalid grade"
    assert grader.get_grade("John Doe") == "Student not found"

def test_security_add_grade_duplicate_student():
    grader = Grader()
    result1 = grader.add_grade("John Doe", 90)
    assert result1 == "Grade added"
    result2 = grader.add_grade("John Doe", 85)
    assert result2 == "Grade already exists"
    assert grader.get_grade("John Doe") == 90

def test_security_get_grade_non_existent_student():
    grader = Grader()
    assert grader.get_grade("Unknown Student") == "Student not found"

def test_security_get_letter_grade_non_existent_student():
    grader = Grader()
    assert grader.get_letter_grade("Unknown Student") == "Student not found"

def test_security_get_letter_grade_valid_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", 90)
    assert result == "Grade added"
    assert grader.get_letter_grade("John Doe") == "A"

def test_security_get_letter_grade_boundary_condition():
    grader = Grader()
    result = grader.add_grade("John Doe", 89)
    assert result == "Grade added"
    assert grader.get_letter_grade("John Doe") == "B"

def test_security_get_letter_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", 0)
    assert result == "Invalid grade"
    assert grader.get_letter_grade("John Doe") == "Student not found"