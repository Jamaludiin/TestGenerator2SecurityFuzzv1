from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(10, 0) == "Division by zero error"

def test_negative_dividend_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(-10, 0) == "Division by zero error"

def test_negative_divisor_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(10, -0) == "Division by zero error"

def test_large_dividend_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(1000000000, 0) == "Division by zero error"

def test_large_divisor_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(0, 1000000000) == "Division by zero error"

def test_float_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(10.5, 0) == "Division by zero error"

def test_float_divisor_divide_by_zero_security():
    calculator = Calculator()
    assert calculator.divide(0, 10.5) == "Division by zero error"

def test_divide_non_numeric_input_security():
    calculator = Calculator()
    assert calculator.divide("a", 5) == "Division by zero error"
    assert calculator.divide(5, "b") == "Division by zero error"