from targets.StudentGradingSystem import *
import pytest


from targets.StudentGradingSystem import Grader

def test_add_grade_invalid_grade():
    grader = Grader()
    assert grader.add_grade("John", -1) == "Invalid grade"

def test_add_grade_grade_out_of_range():
    grader = Grader()
    assert grader.add_grade("John", 101) == "Invalid grade"

def test_get_grade_non_existent_student():
    grader = Grader()
    assert grader.get_grade("Jane") == "Student not found"