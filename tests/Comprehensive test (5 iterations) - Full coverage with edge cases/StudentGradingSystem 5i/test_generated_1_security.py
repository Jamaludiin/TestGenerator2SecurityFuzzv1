from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_add_grade_security_positive():
    grader = Grader()
    assert grader.add_grade("Student1", 80) == "Grade added"
    assert grader.add_grade("Student2", 90) == "Grade added"

def test_add_grade_security_negative_grade():
    grader = Grader()
    assert grader.add_grade("Student1", -1) == "Invalid grade"

def test_add_grade_security_grade_out_of_range():
    grader = Grader()
    assert grader.add_grade("Student1", 101) == "Invalid grade"

def test_get_grade_security_student_found():
    grader = Grader()
    grader.add_grade("Student1", 80)
    assert grader.get_grade("Student1") == "80"

def test_get_grade_security_student_not_found():
    grader = Grader()
    assert grader.get_grade("Student1") == "Student not found"

def test_get_letter_grade_security_student_found():
    grader = Grader()
    grader.add_grade("Student1", 80)
    assert grader.get_letter_grade("Student1") == "B"

def test_get_letter_grade_security_student_not_found():
    grader = Grader()
    assert grader.get_letter_grade("Student1") == "Student not found"

def test_get_letter_grade_security_grade_below_cutoff():
    grader = Grader()
    grader.add_grade("Student1", 79)
    assert grader.get_letter_grade("Student1") == "F"

def test_get_letter_grade_security_grade_above_cutoff():
    grader = Grader()
    grader.add_grade("Student1", 99)
    assert grader.get_letter_grade("Student1") == "A"