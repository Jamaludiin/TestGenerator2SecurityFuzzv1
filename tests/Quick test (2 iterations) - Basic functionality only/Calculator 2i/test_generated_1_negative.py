from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_negative():
    calculator = Calculator()
    result = calculator.add(-10, -20)
    assert result == -30

def test_calculator_subtract_negative():
    calculator = Calculator()
    result = calculator.subtract(20, 10)
    assert result == 10

def test_calculator_divide_negative_division_by_zero():
    calculator = Calculator()
    result = calculator.divide(-10, 0)
    assert result == "Division by zero error"

def test_calculator_divide_positive_division_by_zero():
    calculator = Calculator()
    result = calculator.divide(10, 0)
    assert result == "Division by zero error"

def test_calculator_divide_negative_division():
    calculator = Calculator()
    result = calculator.divide(-10, -20)
    assert result == 0.5

def test_calculator_divide_positive_division():
    calculator = Calculator()
    result = calculator.divide(10, 20)
    assert result == 0.5