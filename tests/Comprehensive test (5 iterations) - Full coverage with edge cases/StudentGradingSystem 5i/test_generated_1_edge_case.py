from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_empty_grader():
    grader = Grader()
    assert grader.grades == {}
    assert grader.get_grade("nonexistent") == "Student not found"
    assert grader.get_letter_grade("nonexistent") == "Student not found"

def test_add_grade_min_value():
    grader = Grader()
    result = grader.add_grade("test_student", 0)
    assert result == "Grade added"
    assert grader.grades == {"test_student": 0}
    assert grader.get_grade("test_student") == "0"
    assert grader.get_letter_grade("test_student") == "F"

def test_add_grade_max_value():
    grader = Grader()
    result = grader.add_grade("test_student", 100)
    assert result == "Grade added"
    assert grader.grades == {"test_student": 100}
    assert grader.get_grade("test_student") == "100"
    assert grader.get_letter_grade("test_student") == "A"

def test_add_invalid_grade():
    grader = Grader()
    result = grader.add_grade("test_student", -1)
    assert result == "Invalid grade"
    assert grader.grades == {}
    result = grader.add_grade("test_student", 101)
    assert result == "Invalid grade"
    assert grader.grades == {}

def test_get_grade_nonexistent():
    grader = Grader()
    assert grader.get_grade("nonexistent") == "Student not found"

def test_get_letter_grade_nonexistent():
    grader = Grader()
    assert grader.get_letter_grade("nonexistent") == "Student not found"

def test_get_letter_grade_at_boundary():
    grader = Grader()
    grader.add_grade("test_student", 90)
    assert grader.get_letter_grade("test_student") == "A"
    grader.add_grade("test_student", 80)
    assert grader.get_letter_grade("test_student") == "B"
    grader.add_grade("test_student", 70)
    assert grader.get_letter_grade("test_student") == "C"
    grader.add_grade("test_student", 60)
    assert grader.get_letter_grade("test_student") == "D"