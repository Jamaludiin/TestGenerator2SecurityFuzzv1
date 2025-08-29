from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_negative_grade():
    grader = Grader()
    assert grader.add_grade("John", -1) == "Invalid grade"

def test_non_numeric_grade():
    grader = Grader()
    assert grader.add_grade("John", "A") == "Invalid grade"

def test_invalid_student():
    grader = Grader()
    assert grader.get_grade(123) == "Student not found"

def test_none_student():
    grader = Grader()
    assert grader.get_grade(None) == "Student not found"

def test_none_grade():
    grader = Grader()
    assert grader.add_grade("John", None) == "Invalid grade"