from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_negative_add_grade_below_zero():
    grader = Grader()
    result = grader.add_grade("Student1", -1)
    assert result == "Invalid grade"

def test_negative_add_grade_above_100():
    grader = Grader()
    result = grader.add_grade("Student1", 101)
    assert result == "Invalid grade"

def test_negative_add_grade_non_string_student():
    grader = Grader()
    result = grader.add_grade(123, 50)
    assert result == "Invalid grade"

def test_negative_get_grade_non_existent_student():
    grader = Grader()
    result = grader.get_grade("Student1")
    assert result == "Student not found"

def test_negative_get_letter_grade_non_existent_student():
    grader = Grader()
    result = grader.get_letter_grade("Student1")
    assert result == "Student not found"

def test_negative_get_letter_grade_below_threshold():
    grader = Grader()
    result = grader.get_letter_grade("Student1")
    assert result == "Student not found"

def test_negative_add_grade_duplicate_student():
    grader = Grader()
    grader.add_grade("Student1", 50)
    result = grader.add_grade("Student1", 60)
    assert result == "Grade added"

def test_negative_add_grade_non_numeric_grade():
    grader = Grader()
    result = grader.add_grade("Student1", "InvalidGrade")
    assert result == "Invalid grade"

def test_negative_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("Student1", 51)
    assert result == "Grade added"