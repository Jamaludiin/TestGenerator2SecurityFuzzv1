from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_divide_by_zero():

    calc = Calculator()
    result = calc.divide(10, 0)
    assert result == "Division by zero error"