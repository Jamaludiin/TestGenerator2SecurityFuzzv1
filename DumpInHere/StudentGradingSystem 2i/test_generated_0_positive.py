from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import StudentGradingSystem

def test_StudentGradingSystem_initialization():
    obj = StudentGradingSystem()
    assert obj is not None

def test_add_grade_valid():
    grader = StudentGradingSystem()
    result = grader.add_grade("Alice", 85)
    assert result == "Grade added"
    assert grader.get_grade("Alice") == 85

def test_add_grade_multiple_students():
    grader = StudentGradingSystem()
    grader.add_grade("Bob", 92)
    grader.add_grade("Charlie", 78)
    assert grader.get_grade("Bob") == 92
    assert grader.get_grade("Charlie") == 78

def test_get_grade_existing():
    grader = StudentGradingSystem()
    grader.add_grade("David", 88)
    result = grader.get_grade("David")
    assert result == 88

def test_get_grade_nonexistent():
    grader = StudentGradingSystem()
    result = grader.get_grade("Eve")
    assert result == "Student not found"

def test_get_letter_grade_a():
    grader = StudentGradingSystem()
    grader.add_grade("Frank", 95)
    result = grader.get_letter_grade("Frank")
    assert result == "A"

def test_get_letter_grade_b():
    grader = StudentGradingSystem()
    grader.add_grade("Grace", 85)
    result = grader.get_letter_grade("Grace")
    assert result == "B"

def test_get_letter_grade_c():
    grader = StudentGradingSystem()
    grader.add_grade("Henry", 75)
    result = grader.get_letter_grade("Henry")
    assert result == "C"

def test_get_letter_grade_d():
    grader = StudentGradingSystem()
    grader.add_grade("Ivy", 65)
    result = grader.get_letter_grade("Ivy")
    assert result == "D"

def test_get_letter_grade_f():
    grader = StudentGradingSystem()
    grader.add_grade("Jack", 55)
    result = grader.get_letter_grade("Jack")
    assert result == "F"