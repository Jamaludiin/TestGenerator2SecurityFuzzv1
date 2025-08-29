from targets.StudentGradingSystem import *
import pytest


from targets.StudentGradingSystem import Grader

def test_add_grade_positive():
    grader = Grader()
    result = grader.add_grade("John", 85)
    assert result == "Grade added"
    assert grader.grades == {"John": 85}

def test_get_grade_positive():
    grader = Grader()
    grader.add_grade("Alice", 95)
    result = grader.get_grade("Alice")
    assert result == "95"

def test_get_letter_grade_positive():
    grader = Grader()
    grader.add_grade("Bob", 92)
    result = grader.get_letter_grade("Bob")
    assert result == "A"