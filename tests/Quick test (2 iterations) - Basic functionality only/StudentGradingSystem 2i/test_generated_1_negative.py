from targets.StudentGradingSystem import *
import pytest


from targets.StudentGradingSystem import Grader

def test_negative_add_grade():
    grader = Grader()
    result = grader.add_grade("John", -10)
    assert result == "Invalid grade"

def test_negative_get_grade():
    grader = Grader()
    result = grader.get_grade("John")
    assert result == "Student not found"

def test_negative_get_letter_grade():
    grader = Grader()
    result = grader.get_letter_grade("John")
    assert result == "Student not found"