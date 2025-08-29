from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_add_grade_input_validation():
    grader = Grader()
    assert grader.add_grade("John", -1) == "Invalid grade"
    assert grader.add_grade("John", 101) == "Invalid grade"

def test_get_grade_type_safety():
    grader = Grader()
    grader.add_grade("John", 90)
    assert type(grader.get_grade("John")) == str
    assert type(grader.get_grade("Jane")) == str

def test_get_letter_grade_type_safety():
    grader = Grader()
    grader.add_grade("John", 90)
    assert type(grader.get_letter_grade("John")) == str
    assert type(grader.get_letter_grade("Jane")) == str

def test_add_grade_error_handling():
    grader = Grader()
    assert "Invalid grade" in grader.add_grade("John", -1)
    assert "Invalid grade" in grader.add_grade("John", 101)

def test_get_grade_student_not_found():
    grader = Grader()
    assert grader.get_grade("John") == "Student not found"

def test_get_letter_grade_student_not_found():
    grader = Grader()
    assert grader.get_letter_grade("John") == "Student not found"