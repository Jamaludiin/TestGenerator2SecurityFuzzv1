from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

@pytest.mark.negative
def test_add_grade_invalid_grade_type():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade("student", "Invalid grade")

@pytest.mark.negative
def test_add_grade_invalid_grade_value():
    grader = Grader()
    assert grader.add_grade("student", 101) == "Invalid grade"

@pytest.mark.negative
def test_add_grade_duplicate_student():
    grader = Grader()
    grader.add_grade("student", 100)
    assert grader.add_grade("student", 90) == "Grade already exists for this student"

@pytest.mark.negative
def test_get_grade_non_existent_student():
    grader = Grader()
    assert grader.get_grade("non-existent-student") == "Student not found"

@pytest.mark.negative
def test_get_grade_existent_student():
    grader = Grader()
    grader.add_grade("student", 100)
    assert grader.get_grade("student") == "100"

@pytest.mark.negative
def test_get_letter_grade_non_existent_student():
    grader = Grader()
    assert grader.get_letter_grade("non-existent-student") == "Student not found"

@pytest.mark.negative
def test_get_letter_grade_existent_student():
    grader = Grader()
    grader.add_grade("student", 100)
    assert grader.get_letter_grade("student") == "A"

@pytest.mark.negative
def test_get_letter_grade_grade_boundary():
    grader = Grader()
    grader.add_grade("student", 89)
    assert grader.get_letter_grade("student") == "B"

@pytest.mark.negative
def test_get_letter_grade_grade_out_of_range():
    grader = Grader()
    grader.add_grade("student", 50)
    assert grader.get_letter_grade("student") == "F"