from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_add_grade_security():
    grader = Grader()
    
    assert grader.add_grade("John Doe", 90) == "Grade added"
    
    assert grader.add_grade("Jane Doe", -1) == "Invalid grade"
    assert grader.add_grade("Jim Doe", 101) == "Invalid grade"
    
    grader.add_grade("John Doe", 90)
    assert grader.add_grade("John Doe", 90) == "Grade added"

def test_get_grade_security():
    grader = Grader()
    
    grader.add_grade("John Doe", 90)
    assert grader.get_grade("John Doe") == "90"
    
    assert grader.get_grade("Jane Doe") == "Student not found"
    
    assert grader.get_grade("Jim Doe") == "Student not found"

def test_get_letter_grade_security():
    grader = Grader()
    
    grader.add_grade("John Doe", 90)
    assert grader.get_letter_grade("John Doe") == "A"
    
    assert grader.get_letter_grade("Jane Doe") == "Student not found"
    
    assert grader.get_letter_grade("Jim Doe") == "Student not found"
    
    grader.add_grade("Jane Doe", 80)
    assert grader.get_letter_grade("Jane Doe") == "B"
    
    grader.add_grade("Jim Doe", 70)
    assert grader.get_letter_grade("Jim Doe") == "C"

def test_add_grade_error_handling():
    grader = Grader()
    try:
        # Expected TypeError
        grader.add_grade(None, 90)
        assert False, "Expected ValueError"
    except TypeError:
        pass
    try:
        # Expected TypeError
        grader.add_grade("", 90)
        assert False, "Expected TypeError"
    except TypeError:
        pass

def test_get_grade_error_handling():
    grader = Grader()
    try:
        # Expected TypeError
        grader.get_grade(None)
        assert False, "Expected TypeError"
    except TypeError:
        pass
    try:
        # Expected TypeError
        grader.get_grade("")
        assert False, "Expected TypeError"
    except TypeError:
        pass

def test_get_letter_grade_error_handling():
    grader = Grader()
    try:
        # Expected TypeError
        grader.get_letter_grade(None)
        assert False, "Expected TypeError"
    except TypeError:
        pass
    try:
        # Expected TypeError
        grader.get_letter_grade("")
        assert False, "Expected TypeError"
    except TypeError:
        pass