from targets.StudentGradingSystem import *
from targets.StudentGradingSystem import Grader
import pytest

@pytest.mark.edge_case
def test_add_grade_edge_cases():
    grader = Grader()
    assert grader.add_grade("John", 100) == "Grade added"
    assert grader.add_grade("Jane", -1) == "Invalid grade"
    assert grader.add_grade("Bob", 101) == "Invalid grade"
    assert grader.add_grade("Alice", 100) == "Grade added"
    assert grader.add_grade("John", 100) == "Grade added"
    assert grader.add_grade("", 100) == "Student not found"
    assert grader.add_grade("John", 100) == "Grade added"

@pytest.mark.edge_case
def test_get_grade_edge_cases():
    grader = Grader()
    assert grader.get_grade("John") == "Student not found"
    grader.add_grade("John", 100)
    assert grader.get_grade("John") == 100
    assert grader.get_grade("") == "Student not found"
    assert grader.get_grade("Jane") == "Student not found"

@pytest.mark.edge_case
def test_get_letter_grade_edge_cases():
    grader = Grader()
    assert grader.get_letter_grade("John") == "Student not found"
    grader.add_grade("John", 90)
    assert grader.get_letter_grade("John") == "A"
    grader.add_grade("John", 89)
    assert grader.get_letter_grade("John") == "B"
    grader.add_grade("Jane", 0)
    assert grader.get_letter_grade("Jane") == "F"
    assert grader.get_letter_grade("") == "Student not found"
    assert grader.get_letter_grade("Jane") == "Student not found"

@pytest.mark.edge_case
def test_add_grade_performance():
    grader = Grader()
    students = [f"Student_{i}" for i in range(10000)]
    grades = [100 for _ in range(10000)]
    for student, grade in zip(students, grades):
        grader.add_grade(student, grade)
    assert len(grader.grades) == 10000

@pytest.mark.edge_case
def test_get_grade_performance():
    grader = Grader()
    students = [f"Student_{i}" for i in range(10000)]
    grades = [100 for _ in range(10000)]
    for student, grade in zip(students, grades):
        grader.add_grade(student, grade)
    for student in students:
        assert grader.get_grade(student) == 100

@pytest.mark.edge_case
def test_get_letter_grade_performance():
    grader = Grader()
    students = [f"Student_{i}" for i in range(10000)]
    grades = [90 for _ in range(10000)]
    for student, grade in zip(students, grades):
        grader.add_grade(student, grade)
    for student in students:
        assert grader.get_letter_grade(student) == "A"

@pytest.mark.edge_case
def test_add_grade_edge_cases_with_exceptions():
    grader = Grader()
    with pytest.raises(TypeError):
        grader.add_grade("John", "A")
    with pytest.raises(TypeError):
        grader.add_grade("John", 100.5)
    with pytest.raises(TypeError):
        grader.add_grade(None, 100)
    with pytest.raises(TypeError):
        grader.add_grade("John", None)
    with pytest.raises(TypeError):
        grader.add_grade("", None)