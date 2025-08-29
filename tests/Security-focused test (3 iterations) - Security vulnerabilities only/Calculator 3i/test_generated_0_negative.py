import pytest
from targets import Calculator

def test_add_negative_input():
    calculator = Calculator()
    try:
        calculator.add(None, 5)
        assert False, "Expected ValueError to be raised"
    except ValueError:
        assert True

def test_add_invalid_input():
    calculator = Calculator()
    try:
        calculator.add("five", 5)
        assert False, "Expected TypeError to be raised"
    except TypeError:
        assert True

def test_divide_zero_denominator():
    calculator = Calculator()
    result = calculator.divide(5, 0)
    assert result == "Division by zero error"

def test_divide_large_numbers():
    calculator = Calculator()
    result = calculator.divide(1000000, 1000)
    assert result == 1000.0

def test_multiply_negative_input():
    calculator = Calculator()
    result = calculator.multiply(-5, 5)
    assert result == -25

def test_subtract_invalid_input():
    calculator = Calculator()
    try:
        calculator.subtract("five", 5)
        assert False, "Expected TypeError to be raised"
    except TypeError:
        assert True