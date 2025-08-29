from targets.StudentGradingSystem import *
import pytest
from targets.StudentGradingSystem import Grader

def test_grader_input_validation():

    grader = Grader()


    with pytest.raises(TypeError):
        grader.add_grade("Student", "invalid")


    with pytest.raises(TypeError):
        grader.add_grade(123, 85)

def test_grader_state_consistency():

    grader = Grader()
    grader.add_grade("Student", 85)
    original_grade = grader.get_grade("Student")
    grader.add_grade("Student", 90)
    updated_grade = grader.get_grade("Student")
    assert updated_grade == 90
    assert updated_grade != original_grade