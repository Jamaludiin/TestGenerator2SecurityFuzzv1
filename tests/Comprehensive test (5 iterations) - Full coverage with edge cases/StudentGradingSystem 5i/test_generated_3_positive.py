from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_valid_student():
    grader = Grader()
    assert grader.add_grade("John Doe", 90) == "Grade added"

def test_add_grade_valid_grade():
    grader = Grader()
    assert grader.add_grade("Jane Doe", 85) == "Grade added"

def test_add_grade_boundary_condition():
    grader = Grader()
    assert grader.add_grade("Bob Smith", 100) == "Grade added"
    assert grader.add_grade("Alice Johnson", 0) == "Invalid grade"

def test_get_grade_valid_student():
    grader = Grader()
    grader.add_grade("John Doe", 90)
    assert grader.get_grade("John Doe") == "90"

def test_get_grade_invalid_student():
    grader = Grader()
    assert grader.get_grade("Invalid Student") == "Student not found"

def test_get_letter_grade_valid_student():
    grader = Grader()
    grader.add_grade("Jane Doe", 90)
    assert grader.get_letter_grade("Jane Doe") == "A"

def test_get_letter_grade_invalid_student():
    grader = Grader()
    assert grader.get_letter_grade("Invalid Student") == "Student not found"

def test_get_letter_grade_boundary_condition():
    grader = Grader()
    grader.add_grade("Bob Smith", 70)
    assert grader.get_letter_grade("Bob Smith") == "C"

def test_get_letter_grade_invalid_grade():
    grader = Grader()
    grader.add_grade("John Doe", 100)
    assert grader.get_letter_grade("John Doe") == "A+"