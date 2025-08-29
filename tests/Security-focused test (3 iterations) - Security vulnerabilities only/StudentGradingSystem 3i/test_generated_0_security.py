from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_invalid_input():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade("student", "invalid grade")

def test_add_grade_out_of_range():
    grader = Grader()
    assert grader.add_grade("student", -1) == "Invalid grade"
    assert grader.add_grade("student", 101) == "Invalid grade"

def test_get_grade_invalid_input():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.get_grade("invalid student")

def test_get_letter_grade_invalid_input():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.get_letter_grade("invalid student")

def test_add_grade_sensitive_info_leak():
    grader = Grader()
    student = "test_student"
    grade = 100
    grader.add_grade(student, grade)
    assert grader.grades[student] == grade

def test_get_grade_sensitive_info_leak():
    grader = Grader()
    student = "test_student"
    grade = 100
    grader.add_grade(student, grade)
    assert grader.get_grade(student) == str(grade)

def test_get_letter_grade_sensitive_info_leak():
    grader = Grader()
    student = "test_student"
    grade = 100
    grader.add_grade(student, grade)
    assert grader.get_letter_grade(student) == "A"