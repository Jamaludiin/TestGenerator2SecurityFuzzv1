from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_edge_case_add_grade_invalid_input():
    grader = Grader()
    grade = -1
    result = grader.add_grade("student1", grade)
    assert result == "Invalid grade"

def test_edge_case_add_grade_boundary_input():
    grader = Grader()
    grade = 0
    result = grader.add_grade("student1", grade)
    assert result == "Invalid grade"

def test_edge_case_add_grade_valid_input():
    grader = Grader()
    grade = 100
    result = grader.add_grade("student1", grade)
    assert result == "Grade added"

def test_edge_case_get_grade_student_found():
    grader = Grader()
    result = grader.add_grade("student1", 90)
    assert result == "Grade added"
    assert grader.get_grade("student1") == "90"

def test_edge_case_get_grade_student_not_found():
    grader = Grader()
    result = grader.add_grade("student1", 90)
    assert result == "Grade added"
    assert grader.get_grade("student2") == "Student not found"

def test_edge_case_get_grade_no_grades():
    grader = Grader()
    assert grader.get_grade("student1") == "Student not found"

def test_edge_case_get_letter_grade_a():
    grader = Grader()
    result = grader.add_grade("student1", 95)
    assert result == "Grade added"
    assert grader.get_letter_grade("student1") == "A"

def test_edge_case_get_letter_grade_b():
    grader = Grader()
    result = grader.add_grade("student1", 82)
    assert result == "Grade added"
    assert grader.get_letter_grade("student1") == "B"

def test_edge_case_get_letter_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("student1", 50)
    assert result == "Grade added"
    assert grader.get_letter_grade("student1") == "F"