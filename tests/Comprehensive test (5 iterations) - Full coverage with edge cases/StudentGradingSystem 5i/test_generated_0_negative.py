from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_negative_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("John", -10)
    assert result == "Invalid grade"

def test_negative_add_grade_grade_above_100():
    grader = Grader()
    result = grader.add_grade("John", 101)
    assert result == "Invalid grade"

def test_negative_get_grade_student_not_found():
    grader = Grader()
    result = grader.get_grade("Jane")
    assert result == "Student not found"

def test_negative_get_grade_valid_student():
    grader = Grader()
    result = grader.get_grade("John")
    assert result == "Student not found"

def test_negative_get_letter_grade_invalid_student():
    grader = Grader()
    result = grader.get_letter_grade("Jane")
    assert result == "Student not found"

def test_negative_get_letter_grade_valid_student():
    grader = Grader()
    result = grader.get_letter_grade("John")
    assert result == "Student not found"

def test_negative_add_grade_empty_student_name():
    grader = Grader()
    result = grader.add_grade("", 80)
    assert result == "Invalid grade"