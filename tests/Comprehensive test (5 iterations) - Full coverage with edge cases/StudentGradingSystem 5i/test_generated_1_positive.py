from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_positive_add_grade():
    grader = Grader()
    result = grader.add_grade('John Doe', 95)
    assert result == 'Grade added'
    assert grader.get_grade('John Doe') == 95

    result = grader.add_grade('Jane Doe', 100)
    assert result == 'Grade added'
    assert grader.get_grade('Jane Doe') == 100

    result = grader.add_grade('Jim Doe', 0)
    assert result == 'Grade added'
    assert grader.get_grade('Jim Doe') == 0

def test_positive_add_multiple_grades():
    grader = Grader()
    grader.add_grade('John Doe', 95)
    grader.add_grade('Jane Doe', 100)
    grader.add_grade('Jim Doe', 0)
    assert grader.get_grade('John Doe') == 95
    assert grader.get_grade('Jane Doe') == 100
    assert grader.get_grade('Jim Doe') == 0

    result = grader.add_grade('Bob Doe', 100)
    assert result == 'Grade added'
    assert grader.get_grade('Bob Doe') == 100

    result = grader.add_grade('Alice Doe', 0)
    assert result == 'Grade added'
    assert grader.get_grade('Alice Doe') == 0

def test_positive_get_grade():
    grader = Grader()
    grader.add_grade('John Doe', 95)
    assert grader.get_grade('John Doe') == 95

    grader.add_grade('Jane Doe', 100)
    assert grader.get_grade('Jane Doe') == 100

    grader.add_grade('Jim Doe', 0)
    assert grader.get_grade('Jim Doe') == 0

    assert grader.get_grade('Invalid Student') == 'Student not found'

def test_positive_get_letter_grade():
    grader = Grader()
    grader.add_grade('John Doe', 95)
    assert grader.get_letter_grade('John Doe') == 'A'

    grader.add_grade('Jane Doe', 100)
    assert grader.get_letter_grade('Jane Doe') == 'A'

    grader.add_grade('Jim Doe', 0)
    assert grader.get_letter_grade('Jim Doe') == 'F'

    assert grader.get_letter_grade('Invalid Student') == 'Student not found'

def test_positive_add_grade_invalid_grade():
    grader = Grader()
    result = grader.add_grade('John Doe', 101)
    assert result == 'Invalid grade'

    result = grader.add_grade('Jane Doe', -1)
    assert result == 'Invalid grade'

def test_positive_get_grade_non_existent_student():
    grader = Grader()
    assert grader.get_grade('Invalid Student') == 'Student not found'

def test_positive_get_letter_grade_non_existent_student():
    grader = Grader()
    assert grader.get_letter_grade('Invalid Student') == 'Student not found'