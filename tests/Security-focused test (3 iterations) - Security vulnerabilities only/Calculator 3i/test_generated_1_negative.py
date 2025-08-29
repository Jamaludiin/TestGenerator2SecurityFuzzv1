from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_divide_by_zero_security_vulnerability():
    calculator = Calculator()
    assert calculator.divide(10, 0) == "Division by zero error"

def test_input_validation_positive_integer():
    calculator = Calculator()
    assert calculator.add(10, 10) == 20

def test_input_validation_negative_integer():
    calculator = Calculator()
    assert calculator.subtract(10, 10) == 0

def test_input_validation_positive_float():
    calculator = Calculator()
    assert calculator.multiply(10.5, 2) == 21.0

def test_input_validation_negative_float():
    calculator = Calculator()
    assert calculator.divide(10.5, -2) == -5.25

def test_input_validation_invalid_type():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add('a', 10)

def test_input_validation_invalid_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add(None, 10)