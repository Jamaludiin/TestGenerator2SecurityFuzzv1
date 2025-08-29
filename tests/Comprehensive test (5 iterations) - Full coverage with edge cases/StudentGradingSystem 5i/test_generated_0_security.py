from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_security():
    grader = Grader()

    assert grader.add_grade("Alice", 85) == "Grade added"
    
    assert grader.add_grade("Bob", -1) == "Invalid grade"
    assert grader.add_grade("Charlie", 101) == "Invalid grade"
    
    assert grader.add_grade("Dave", None) == "Invalid grade"

def test_get_grade_security():
    grader = Grader()

    grader.add_grade("Alice", 85)
    assert grader.get_grade("Alice") == "85"
    
    assert grader.get_grade("Bob") == "Student not found"
    
    grader.add_grade(None, 85)
    assert grader.get_grade(None) == "Student not found"

def test_get_letter_grade_security():
    grader = Grader()

    grader.add_grade("Alice", 85)
    assert grader.get_letter_grade("Alice") == "B"
    
    assert grader.get_letter_grade("Bob") == "Student not found"
    
    grader.add_grade(None, 85)
    assert grader.get_letter_grade(None) == "Student not found"
    
    grader.add_grade("Charlie", 50)
    assert grader.get_letter_grade("Charlie") == "F"

def test_add_grade_multiple_security():
    grader = Grader()

    grader.add_grade("Alice", 85)
    grader.add_grade("Bob", 90)
    assert grader.get_grade("Alice") == "85"
    assert grader.get_grade("Bob") == "90"

def test_add_grade_same_student_multiple_security():
    grader = Grader()

    grader.add_grade("Alice", 85)
    grader.add_grade("Alice", 90)
    assert grader.get_grade("Alice") == "90"

def test_get_grade_from_add_grade_security():
    grader = Grader()

    assert grader.get_grade("Alice") == "Student not found"
    grader.add_grade("Alice", 85)
    assert grader.get_grade("Alice") == "85"