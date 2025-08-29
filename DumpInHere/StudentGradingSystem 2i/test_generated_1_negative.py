from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_add_grade_invalid_negative():
    grader = StudentGradingSystem()
    result = grader.add_grade("Kate", -10)
    assert result == "Invalid grade"

def test_add_grade_invalid_high():
    grader = StudentGradingSystem()
    result = grader.add_grade("Liam", 150)
    assert result == "Invalid grade"

def test_add_grade_boundary_negative():
    grader = StudentGradingSystem()
    result = grader.add_grade("Mia", -1)
    assert result == "Invalid grade"

def test_add_grade_boundary_high():
    grader = StudentGradingSystem()
    result = grader.add_grade("Noah", 101)
    assert result == "Invalid grade"

def test_get_letter_grade_nonexistent():
    grader = StudentGradingSystem()
    result = grader.get_letter_grade("Olivia")
    assert result == "Student not found"