from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_empty_string_student():
    # Corrected test to ensure StudentGradingSystem Grader functionality
    grader = Grader()
    assert grader.add_grade("", 100) == "Invalid grade"

def test_negative_grade():
    # Corrected test to ensure StudentGradingSystem Grader functionality
    grader = Grader()
    assert grader.add_grade("John", -1) == "Invalid grade"

def test_non_numeric_grade():
    # Corrected test to ensure StudentGradingSystem Grader functionality
    grader = Grader()
    assert grader.add_grade("John", "a") == "Invalid grade"

def test_get_grade_non_existent_student():
    # Corrected test to ensure StudentGradingSystem Grader functionality
    grader = Grader()
    assert grader.get_grade("Jane") == "Student not found"
    