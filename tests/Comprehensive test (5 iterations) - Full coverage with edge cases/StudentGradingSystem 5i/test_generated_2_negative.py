from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest


def test_add_grade_zero_weight():
    """
    Test add_grade function with zero weight.
    """
    grader = Grader()
    result = grader.add_grade("Student1", 0)
    assert result == "Invalid grade"


def test_add_grade_hundred_weight():
    """
    Test add_grade function with hundred weight.
    """
    grader = Grader()
    result = grader.add_grade("Student1", 100)
    assert result == "Invalid grade"


def test_add_grade_negative_weight():
    """
    Test add_grade function with negative weight.
    """
    grader = Grader()
    result = grader.add_grade("Student1", -1)
    assert result == "Invalid grade"


def test_add_grade_non_string_student():
    """
    Test add_grade function with non-string student.
    """
    grader = Grader()
    result = grader.add_grade(123, 50)
    assert result == "Invalid grade"


def test_get_grade_non_existent_student():
    """
    Test get_grade function with non-existent student.
    """
    grader = Grader()
    result = grader.get_grade("NonExistentStudent")
    assert result == "Student not found"


def test_get_letter_grade_zero():
    """
    Test get_letter_grade function with zero grade.
    """
    grader = Grader()
    grader.add_grade("Student1", 0)
    result = grader.get_letter_grade("Student1")
    assert result == "F"


def test_get_letter_grade_above_100():
    """
    Test get_letter_grade function with grade above 100.
    """
    grader = Grader()
    result = grader.get_letter_grade("Student1")
    assert result == "Student not found"


def test_grader_add_multiple_grades():
    """
    Test adding multiple grades.
    """
    grader = Grader()
    result1 = grader.add_grade("Student1", 50)
    result2 = grader.add_grade("Student2", 75)
    assert result1 == "Grade added"
    assert result2 == "Grade added"


def test_grader_add_grade_with_invalid_input():
    """
    Test adding grade with invalid input.
    """
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade("Student1", "InvalidGrade")