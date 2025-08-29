from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_negative_grade():
    grader = Grader()
    result = grader.add_grade("Student1", -10)
    assert result == "Invalid grade", f"Expected 'Invalid grade' but got {result}"

def test_add_grade_invalid_grade_type():
    grader = Grader()
    result = grader.add_grade("Student2", "Invalid")
    assert result == "Invalid grade", f"Expected 'Invalid grade' but got {result}"

def test_add_grade_non_string_student():
    grader = Grader()
    result = grader.add_grade(123, 90)
    assert result == "Invalid grade", f"Expected 'Invalid grade' but got {result}"

def test_get_grade_non_existent_student():
    grader = Grader()
    result = grader.get_grade("NonExistentStudent")
    assert result == "Student not found", f"Expected 'Student not found' but got {result}"

def test_get_grade_valid_student():
    grader = Grader()
    grader.add_grade("Student3", 85)
    result = grader.get_grade("Student3")
    assert result == "85", f"Expected '85' but got {result}"

def test_get_letter_grade_non_existent_student():
    grader = Grader()
    result = grader.get_letter_grade("NonExistentStudent")
    assert result == "Student not found", f"Expected 'Student not found' but got {result}"

def test_get_letter_grade_valid_student():
    grader = Grader()
    grader.add_grade("Student4", 95)
    result = grader.get_letter_grade("Student4")
    assert result == "A", f"Expected 'A' but got {result}"

def test_get_letter_grade_invalid_grade():
    grader = Grader()
    with pytest.raises(KeyError):
        grader.get_letter_grade("Student5")