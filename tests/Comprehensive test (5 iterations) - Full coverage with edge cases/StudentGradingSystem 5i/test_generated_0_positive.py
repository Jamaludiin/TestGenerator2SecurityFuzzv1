from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_init():
    grader = Grader()
    assert grader.grades == {}

def test_add_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", 90)
    assert result == "Grade added"
    assert grader.grades == {"John Doe": 90}

def test_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("John Doe", 101)
    assert result == "Invalid grade"
    assert grader.grades == {}

def test_get_grade():
    grader = Grader()
    grader.add_grade("John Doe", 90)
    result = grader.get_grade("John Doe")
    assert result == "90"

def test_get_grade_not_found():
    grader = Grader()
    result = grader.get_grade("John Doe")
    assert result == "Student not found"

def test_get_letter_grade():
    grader = Grader()
    grader.add_grade("John Doe", 90)
    result = grader.get_letter_grade("John Doe")
    assert result == "A"

def test_get_letter_grade_below_cutoff():
    grader = Grader()
    grader.add_grade("John Doe", 50)
    result = grader.get_letter_grade("John Doe")
    assert result == "F"

def test_get_letter_grade_above_cutoff():
    grader = Grader()
    grader.add_grade("John Doe", 95)
    result = grader.get_letter_grade("John Doe")
    assert result == "A"