from targets.StudentGradingSystem import *
import pytest


from targets.StudentGradingSystem import Grader

def test_add_grade_positive():
    grader = Grader()
    result = grader.add_grade("Alice", 85)
    assert result == "Grade added"
    assert grader.get_grade("Alice") == "85"

def test_get_grade_positive():
    grader = Grader()
    grader.add_grade("Bob", 92)
    result = grader.get_grade("Bob")
    assert result == "92"

def test_get_letter_grade_positive():
    grader = Grader()
    grader.add_grade("Charlie", 95)
    result = grader.get_letter_grade("Charlie")
    assert result == "A"