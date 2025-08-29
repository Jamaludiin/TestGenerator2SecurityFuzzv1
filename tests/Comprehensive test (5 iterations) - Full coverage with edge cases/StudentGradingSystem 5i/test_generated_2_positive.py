from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_init():
    grader = Grader()
    assert grader.grades == {}

def test_add_grade_valid_grade():
    grader = Grader()
    result = grader.add_grade("Alice", 80)
    assert result == "Grade added"
    assert grader.grades == {"Alice": 80}

def test_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade("Alice", 110)
    assert result == "Invalid grade"
    assert grader.grades == {}

def test_add_grade_multiple_students():
    grader = Grader()
    result1 = grader.add_grade("Alice", 80)
    result2 = grader.add_grade("Bob", 90)
    assert result1 == "Grade added"
    assert result2 == "Grade added"
    assert grader.grades == {"Alice": 80, "Bob": 90}

def test_get_grade_valid_student():
    grader = Grader()
    result1 = grader.add_grade("Alice", 80)
    assert result1 == "Grade added"
    assert grader.grades == {"Alice": 80}
    assert grader.get_grade("Alice") == "80"

def test_get_grade_invalid_student():
    grader = Grader()
    assert grader.get_grade("Alice") == "Student not found"

def test_get_letter_grade_valid_student():
    grader = Grader()
    result1 = grader.add_grade("Alice", 80)
    assert result1 == "Grade added"
    assert grader.grades == {"Alice": 80}
    assert grader.get_letter_grade("Alice") == "B"

def test_get_letter_grade_invalid_student():
    grader = Grader()
    assert grader.get_letter_grade("Alice") == "Student not found"

def test_get_letter_grade_low_grade():
    grader = Grader()
    result1 = grader.add_grade("Alice", 60)
    assert result1 == "Grade added"
    assert grader.grades == {"Alice": 60}
    assert grader.get_letter_grade("Alice") == "D"

def test_get_letter_grade_high_grade():
    grader = Grader()
    result1 = grader.add_grade("Alice", 95)
    assert result1 == "Grade added"
    assert grader.grades == {"Alice": 95}
    assert grader.get_letter_grade("Alice") == "A"

def test_get_letter_grade_boundary_grade():
    grader = Grader()
    result1 = grader.add_grade("Alice", 70)
    assert result1 == "Grade added"
    assert grader.grades == {"Alice": 70}
    assert grader.get_letter_grade("Alice") == "C"