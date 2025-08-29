from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_edge_case_min_value():
    grader = Grader()
    assert grader.add_grade("Student1", -1) == "Invalid grade"
    assert grader.grades == {}

def test_add_grade_edge_case_max_value():
    grader = Grader()
    assert grader.add_grade("Student1", 100) == "Grade added"
    assert grader.grades == {"Student1": 100}

def test_add_grade_edge_case_out_of_range_value():
    grader = Grader()
    assert grader.add_grade("Student1", 101) == "Invalid grade"
    assert grader.grades == {}

def test_add_grade_edge_case_invalid_type():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade("Student1", "InvalidGrade")

def test_get_grade_edge_case_not_found():
    grader = Grader()
    assert grader.get_grade("Student1") == "Student not found"
    assert grader.grades == {}

def test_get_grade_edge_case_found():
    grader = Grader()
    grader.add_grade("Student1", 90)
    assert grader.get_grade("Student1") == "90"

def test_get_letter_grade_edge_case_not_found():
    grader = Grader()
    assert grader.get_letter_grade("Student1") == "Student not found"
    assert grader.grades == {}

def test_get_letter_grade_edge_case_A():
    grader = Grader()
    grader.add_grade("Student1", 95)
    assert grader.get_letter_grade("Student1") == "A"

def test_get_letter_grade_edge_case_B():
    grader = Grader()
    grader.add_grade("Student1", 85)
    assert grader.get_letter_grade("Student1") == "B"

def test_get_letter_grade_edge_case_F():
    grader = Grader()
    grader.add_grade("Student1", 45)
    assert grader.get_letter_grade("Student1") == "F"


Note that I removed the unindented assertions in `test_get_letter_grade_edge_case_A`, `test_get_letter_grade_edge_case_B`, and `test_get_letter_grade_edge_case_F` since the grades dictionary should remain the same after the `add_grade` method is called.