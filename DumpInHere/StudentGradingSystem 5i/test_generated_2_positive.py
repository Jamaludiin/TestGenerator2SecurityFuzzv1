from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_grader_initialization():

    grader = Grader()
    assert grader is not None
    assert hasattr(grader, 'grades')
    assert grader.grades == {}

def test_grader_add_grade_valid():

    grader = Grader()
    result = grader.add_grade("Alice", 85)
    assert result == "Grade added"
    assert grader.grades["Alice"] == 85

def test_grader_get_grade_existing():

    grader = Grader()
    grader.add_grade("Bob", 92)
    result = grader.get_grade("Bob")
    assert result == 92

def test_grader_get_letter_grade_a():

    grader = Grader()
    grader.add_grade("Charlie", 95)
    result = grader.get_letter_grade("Charlie")
    assert result == "A"

def test_grader_get_letter_grade_b():

    grader = Grader()
    grader.add_grade("David", 85)
    result = grader.get_letter_grade("David")
    assert result == "B"