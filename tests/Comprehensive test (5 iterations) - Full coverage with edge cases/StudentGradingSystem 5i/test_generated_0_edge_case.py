from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

def test_add_grade_edge_cases():
    grader = Grader()
    
    assert grader.add_grade("Student1", -1) == "Invalid grade"
    assert grader.add_grade("Student2", 101) == "Invalid grade"
    
    assert grader.add_grade("Student3", 50) == "Grade added"
    assert grader.add_grade("Student3", 90) == "Grade added"
    
    assert grader.add_grade("Student1", 80) == "Grade added"
    assert grader.add_grade("Student1", 70) == "Grade added"

def test_get_grade_edge_cases():
    grader = Grader()
    
    grader.add_grade("Student1", 90)
    assert grader.get_grade("Student1") == "90"
    
    assert grader.get_grade("Student2") == "Student not found"
    
    del grader.grades["Student1"]
    assert grader.get_grade("Student1") == "Student not found"

def test_get_letter_grade_edge_cases():
    grader = Grader()
    
    grader.add_grade("Student1", 95)
    assert grader.get_letter_grade("Student1") == "A"
    
    grader.add_grade("Student2", 75)
    assert grader.get_letter_grade("Student2") == "C"
    
    grader.add_grade("Student3", 40)
    assert grader.get_letter_grade("Student3") == "F"
    
    assert grader.get_letter_grade("Student4") == "Student not found"

def test_add_grade_performance():
    grader = Grader()
    
    for i in range(1000):
        grader.add_grade(f"Student{i}", 90)
    assert len(grader.grades) == 1000

def test_get_grade_performance():
    grader = Grader()
    
    for i in range(1000):
        grader.add_grade(f"Student{i}", 90)
    for i in range(1000):
        assert grader.get_grade(f"Student{i}") == str(90)

def test_get_letter_grade_performance():
    grader = Grader()
    
    for i in range(1000):
        grader.add_grade(f"Student{i}", 90)
    for i in range(1000):
        assert grader.get_letter_grade(f"Student{i}") == "A"

def test_add_grade_exception():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade(123, 90)
