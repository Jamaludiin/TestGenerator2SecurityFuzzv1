from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader


def test_grader_positive_add_grade():
    grader = Grader()
    assert grader.add_grade("John", 90) == "Grade added"
    assert grader.add_grade("Jane", 50) == "Grade added"
    assert grader.add_grade("John", 90) == "Grade added"


def test_grader_positive_get_grade():
    grader = Grader()
    grader.add_grade("John", 90)
    assert grader.get_grade("John") == "90"
    assert grader.get_grade("Jane") == "Student not found"
    assert grader.get_grade("John") == "90"


def test_grader_positive_get_letter_grade():
    grader = Grader()
    grader.add_grade("John", 90)
    assert grader.get_letter_grade("John") == "A"
    grader.add_grade("Jane", 50)
    assert grader.get_letter_grade("Jane") == "D"
    assert grader.get_letter_grade("John") == "A"


def test_grader_positive_multi_students():
    grader = Grader()
    grader.add_grade("John", 90)
    grader.add_grade("Jane", 50)
    grader.add_grade("Bob", 70)
    assert grader.get_letter_grade("John") == "A"
    assert grader.get_letter_grade("Jane") == "D"
    assert grader.get_letter_grade("Bob") == "C"


def test_grader_positive_multiple_grades_per_student():
    grader = Grader()
    grader.add_grade("John", 90)
    grader.add_grade("John", 80)
    assert grader.get_letter_grade("John") == "B"


def test_grader_negative_invalid_grade():
    grader = Grader()
    assert grader.add_grade("John", -1) == "Invalid grade"
    assert grader.add_grade("John", 101) == "Invalid grade"


def test_grader_negative_non_existent_student():
    grader = Grader()
    assert grader.get_grade("John") == "Student not found"
    assert grader.get_letter_grade("John") == "Student not found"