from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_grader_grade_boundaries():

    grader = Grader()


    grader.add_grade("Student1", 0)
    grader.add_grade("Student2", 100)
    grader.add_grade("Student3", 90)
    grader.add_grade("Student4", 89)

    assert grader.get_letter_grade("Student1") == "F"
    assert grader.get_letter_grade("Student2") == "A"
    assert grader.get_letter_grade("Student3") == "A"
    assert grader.get_letter_grade("Student4") == "B"

def test_grader_multiple_students():

    grader = Grader()
    grader.add_grade("Alice", 85)
    grader.add_grade("Bob", 92)
    grader.add_grade("Charlie", 78)

    assert grader.get_grade("Alice") == 85
    assert grader.get_grade("Bob") == 92
    assert grader.get_grade("Charlie") == 78