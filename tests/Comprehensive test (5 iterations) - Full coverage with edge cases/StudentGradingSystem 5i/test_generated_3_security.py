from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("Test Student", -1)
    assert result == "Invalid grade"

def test_add_grade_out_of_range_grade():
    grader = Grader()
    result = grader.add_grade("Test Student", 101)
    assert result == "Invalid grade"

def test_add_grade_multiple_students():
    grader = Grader()
    grader.add_grade("Test Student 1", 90)
    grader.add_grade("Test Student 2", 80)
    assert grader.grades == {"Test Student 1": 90, "Test Student 2": 80}

def test_get_grade_valid_student():
    grader = Grader()
    grader.add_grade("Test Student", 90)
    result = grader.get_grade("Test Student")
    assert result == "90"

def test_get_grade_invalid_student():
    grader = Grader()
    result = grader.get_grade("Unknown Student")
    assert result == "Student not found"

def test_get_letter_grade_valid_student_a():
    grader = Grader()
    grader.add_grade("Test Student", 95)
    result = grader.get_letter_grade("Test Student")
    assert result == "A"

def test_get_letter_grade_valid_student_f():
    grader = Grader()
    grader.add_grade("Test Student", 50)
    result = grader.get_letter_grade("Test Student")
    assert result == "F"

def test_get_letter_grade_invalid_student():
    grader = Grader()
    result = grader.get_letter_grade("Unknown Student")
    assert result == "Student not found"