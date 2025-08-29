from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_add_grade_negative_grade():
    grader = Grader()
    response = grader.add_grade("Student1", -1)
    assert response == "Invalid grade"

def test_add_grade_grade_out_of_range():
    grader = Grader()
    response = grader.add_grade("Student1", 101)
    assert response == "Invalid grade"

def test_get_grade_non_existent_student():
    grader = Grader()
    response = grader.get_grade("NonExistentStudent")
    assert response == "Student not found"

def test_get_letter_grade_non_existent_student():
    grader = Grader()
    response = grader.get_letter_grade("NonExistentStudent")
    assert response == "Student not found"