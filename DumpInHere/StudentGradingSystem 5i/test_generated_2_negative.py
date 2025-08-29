from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_grader_add_grade_invalid():

    grader = Grader()
    result = grader.add_grade("Alice", -1)
    assert result == "Invalid grade"
    assert "Alice" not in grader.grades

def test_grader_add_grade_above_100():

    grader = Grader()
    result = grader.add_grade("Bob", 150)
    assert result == "Invalid grade"

def test_grader_get_grade_nonexistent():

    grader = Grader()
    result = grader.get_grade("Unknown")
    assert result == "Student not found"

def test_grader_get_letter_grade_nonexistent():

    grader = Grader()
    result = grader.get_letter_grade("Unknown")
    assert result == "Student not found"